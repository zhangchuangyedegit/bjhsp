import requests
import json
import time

# 目标电话号码和公司
target_phone = "15937098754"
expected_company = "北京科技创新有限公司"
# 测试文件名
test_file_path = "test_phone_company.txt"

# 获取JWT令牌
def get_token():
    url = "http://localhost:8001/token"
    data = {
        "username": "admin",
        "password": "admin123"
    }
    response = requests.post(url, data=data)
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        print(f"获取令牌失败: {response.status_code} - {response.text}")
        return None

# 上传测试文件
def upload_test_file(token):
    url = "http://localhost:8001/upload-document"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    with open(test_file_path, "rb") as f:
        files = {
            "file": (test_file_path, f, "text/plain")
        }
        response = requests.post(url, headers=headers, files=files)
        if response.status_code == 200:
            print(f"文件上传成功: {response.json()}")
            return True
        else:
            print(f"文件上传失败: {response.status_code} - {response.text}")
            return False

# 检索电话号码
def search_phone_number(token):
    url = "http://localhost:8001/rag-query"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = {
        "query": target_phone,
        "n_results": 5
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        results = response.json()
        print(f"检索结果: {json.dumps(results, ensure_ascii=False, indent=2)}")
        return results
    else:
        print(f"检索失败: {response.status_code} - {response.text}")
        return None

# 验证检索结果
def verify_results(results):
    if not results or "answer" not in results:
        print("检索结果为空或格式不正确")
        return False

    print(f"AI回答: {results['answer']}")
    
    # 检查回答中是否包含预期的公司名称
    if expected_company in results['answer'] and target_phone in results['answer']:
        print(f"成功找到关联信息: {expected_company} - {target_phone}")
        return True
    
    # 检查引用文档中是否包含关联信息
    if "references" in results:
        for ref in results['references']:
            if expected_company in ref.get('full_text', '') and target_phone in ref.get('full_text', ''):
                print(f"在引用文档中找到关联信息: {expected_company} - {target_phone}")
                print(f"但AI回答未提及，可能需要优化提示模板。")
                return True

    print(f"未找到{target_phone}与{expected_company}的关联信息")
    return False

if __name__ == "__main__":
    # 获取令牌
    token = get_token()
    if token:
        # 上传测试文件
        if upload_test_file(token):
            # 等待文件处理完成
            print("等待文件处理完成...")
            time.sleep(3)
            # 检索电话号码
            results = search_phone_number(token)
            # 验证检索结果
            verify_results(results)
    else:
        print("无法获取令牌，测试终止")