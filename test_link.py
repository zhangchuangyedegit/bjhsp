import requests

# 测试管理员后台链接是否可访问
test_port = 8000
admin_url = f'http://localhost:{test_port}/static/admin_dashboard.html'

print(f'测试链接: {admin_url}')

try:
    response = requests.get(admin_url)
    print(f'状态码: {response.status_code}')
    print(f'响应头: {response.headers}')
    print(f'响应内容长度: {len(response.text)} 字节')
    print(f'响应内容前100个字符: {response.text[:100]}...')
# 检查登录状态检查逻辑是否正常工作
    if "window.location.href = '/static/login.html'" in response.text:
        print('登录状态检查逻辑正常工作')
    else:
        print('未找到登录状态检查逻辑')

except Exception as e:
    print(f'无法访问链接: {str(e)}')