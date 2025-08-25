import time
import requests
import json

# 配置信息
BASE_URL = 'http://localhost:8001'
# 尝试不同的上传端点URL
UPLOAD_ENDPOINT = f'{BASE_URL}/api/upload'
SEARCH_ENDPOINT = f'{BASE_URL}/api/search'
TEST_FILE_PATH = 'test_search_info.txt'
TEST_PHONE = '13812345678'
EXPECTED_COMPANY = '上海科技发展有限公司'

# 注意：为了快速测试，这里直接使用一个假设的有效令牌
# 在实际环境中，应该通过正确的登录流程获取令牌
def get_jwt_token():
    # 尝试从环境变量获取令牌，如果没有则使用默认值
    import os
    token = os.environ.get('TEST_JWT_TOKEN', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6InRlc3QiLCJleHAiOjE3MTk5OTk5OTl9.1234567890abcdefghijklmnopqrstuvwxyz')
    print('Using test JWT token (for testing purposes only)')
    return token

# 检查文件是否存在
def check_file_exists(file_path):
    import os
    if os.path.exists(file_path):
        print(f'File {file_path} exists')
        print(f'File size: {os.path.getsize(file_path)} bytes')
        return True
    else:
        print(f'File {file_path} does not exist')
        return False

# 上传测试文件
def upload_test_file(token):
    # 先检查文件是否存在
    if not check_file_exists(TEST_FILE_PATH):
        return False

    headers = {'Authorization': f'Bearer {token}'}
    try:
        with open(TEST_FILE_PATH, 'rb') as f:
            files = {'file': (TEST_FILE_PATH, f, 'text/plain')}
            print(f'Uploading to {UPLOAD_ENDPOINT}')
            response = requests.post(UPLOAD_ENDPOINT, headers=headers, files=files)
            print(f'Upload response status code: {response.status_code}')
            print(f'Upload response headers: {response.headers}')
            if response.status_code == 200:
                print(f'Successfully uploaded {TEST_FILE_PATH}')
                print(f'Upload response: {response.text}')
                return True
            else:
                print(f'Failed to upload {TEST_FILE_PATH}: {response.text}')
                # 尝试另一个可能的上传端点
                alt_upload_endpoint = f'{BASE_URL}/upload'
                print(f'Trying alternative upload endpoint: {alt_upload_endpoint}')
                response = requests.post(alt_upload_endpoint, headers=headers, files=files)
                if response.status_code == 200:
                    print(f'Successfully uploaded to alternative endpoint')
                    print(f'Upload response: {response.text}')
                    return True
                else:
                    print(f'Failed to upload to alternative endpoint: {response.text}')
                    return False
    except Exception as e:
        print(f'Error during file upload: {e}')
        return False

# 搜索电话号码
def search_phone_number(token, phone_number):
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    data = {'query': phone_number}
    response = requests.post(SEARCH_ENDPOINT, headers=headers, json=data)
    if response.status_code == 200:
        return response.json()
    else:
        print(f'Failed to search: {response.text}')
        return None

# 验证搜索结果
def verify_search_result(result, expected_company):
    if not result:
        return False, 'No search result'

    answer = result.get('answer', '')
    print(f'Search answer: {answer}')

    # 检查是否包含预期的公司名称
    if expected_company in answer:
        return True, f'Success! Found {expected_company} in search result'
    else:
        # 检查相关文档
        documents = result.get('documents', [])
        for doc in documents:
            if expected_company in doc.get('content', ''):
                return True, f'Success! Found {expected_company} in related documents'
        return False, f'Failed to find {expected_company} in search result or related documents'

# 检查首页静态页面
def check_home_page():
    try:
        response = requests.get(f'{BASE_URL}/static/login.html')
        if response.status_code == 200:
            print('Home page is accessible')
            return True
        else:
            print(f'Home page returned status code {response.status_code}')
            return False
    except Exception as e:
        print(f'Error accessing home page: {e}')
        return False

# 主函数
def main():
    print(f'Starting test for phone number {TEST_PHONE}')

    # 检查首页静态页面
    home_page_ok = check_home_page()
    if not home_page_ok:
        print('Home page is not accessible, which may affect search functionality')
    else:
        print('Home page is accessible, continuing with test')

    # 获取JWT令牌
    token = get_jwt_token()
    if not token:
        print('Exiting test due to authentication failure')
        return

    # 上传测试文件
    upload_success = upload_test_file(token)
    if not upload_success:
        print('Exiting test due to file upload failure')
        return

    # 等待文件索引完成
    print('Waiting for file to be indexed...')
    time.sleep(5)  # 等待5秒让系统有时间索引文件

    # 搜索电话号码
    search_result = search_phone_number(token, TEST_PHONE)
    if not search_result:
        print('Exiting test due to search failure')
        return

    # 验证搜索结果
    success, message = verify_search_result(search_result, EXPECTED_COMPANY)
    print(message)

    # 输出完整搜索结果供调试
    print('\nFull search result:')
    print(json.dumps(search_result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()