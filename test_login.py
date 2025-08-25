import requests

# 测试登录页面访问
login_url = 'http://localhost:8000/static/login.html'
response = requests.get(login_url)
print(f'登录页面状态码: {response.status_code}')
print(f'登录页面内容长度: {len(response.text)} 字节')

# 测试后台管理页面访问(未登录状态)
dashboard_url = 'http://localhost:8000/static/admin_dashboard.html'
response = requests.get(dashboard_url)
print(f'未登录状态下访问后台管理页面状态码: {response.status_code}')
print(f'未登录状态下后台管理页面内容长度: {len(response.text)} 字节')

# 尝试模拟登录
login_data = {'username': 'admin', 'password': 'password'}
with requests.Session() as s:
    # 提交登录表单
    login_response = s.post(login_url, data=login_data)
    print(f'登录请求状态码: {login_response.status_code}')
    
    # 登录后访问后台管理页面
    dashboard_response = s.get(dashboard_url)
    print(f'登录后访问后台管理页面状态码: {dashboard_response.status_code}')
    print(f'登录后后台管理页面内容长度: {len(dashboard_response.text)} 字节')