import requests
import os

# 获取访问令牌
token_url = 'http://localhost:8001/token'
credentials = {
    'username': 'admin',
    'password': 'admin123'
}

token_response = requests.post(token_url, data=credentials)
print(f'令牌请求状态码: {token_response.status_code}')
print(f'令牌响应内容: {token_response.text}')

if token_response.status_code == 200:
    token_data = token_response.json()
    access_token = token_data['access_token']
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {access_token}'
    }

    # 读取测试文件内容
    with open('test_phone_number.txt', 'r', encoding='utf-8') as f:
        text = f.read()

    # 调用process-text端点
    process_url = 'http://localhost:8001/process-text'
    process_data = {
        'text': text,
        'metadata': {
            'source': 'test_phone_number.txt',
            'type': 'test_file'
        }
    }

    process_response = requests.post(process_url, headers=headers, json=process_data)
    print(f'处理文本响应状态码: {process_response.status_code}')
    print(f'处理文本响应内容: {process_response.text}')

    # 调用rag-query端点测试检索
    query_url = 'http://localhost:8001/rag-query'
    query_data = {
        'query': '15937098754属于哪家公司?'
    }

    query_response = requests.post(query_url, headers=headers, json=query_data)
    print(f'查询响应状态码: {query_response.status_code}')
    print(f'查询响应内容: {query_response.text}')
else:
    print('获取令牌失败，无法继续测试')