import requests
import time
import json

# 测试管理员后台页面重定向问题

def test_admin_dashboard_redirect():
    print("=== 测试管理员后台页面重定向 ===")
    
    # 测试1: 未登录状态访问管理员后台
    print("\n测试1: 未登录状态访问管理员后台")
    session = requests.Session()
    response = session.get("http://localhost:8000/static/admin_dashboard.html", allow_redirects=False)
    print(f"状态码: {response.status_code}")
    print(f"响应头: {response.headers}")
    
    if response.status_code == 302 and '/static/login.html' in response.headers.get('Location', ''):
        print("✓ 测试通过: 未登录状态正确重定向到登录页面")
    else:
        print("✗ 测试失败: 未登录状态未正确重定向")
    
    # 测试2: 模拟登录后访问管理员后台
    print("\n测试2: 模拟登录后访问管理员后台")
    session = requests.Session()
    
    # 模拟登录 - 设置localStorage需要通过JavaScript，这里我们直接设置Cookie
    # 注意: 这只是简化的模拟，实际登录需要调用登录API
    login_data = {
        'username': 'admin',
        'password': 'admin123'
    }
    
    # 尝试登录
    login_response = session.post("http://localhost:8000/token", data=login_data)
    print(f"登录状态码: {login_response.status_code}")
    
    if login_response.status_code == 200:
        # 登录成功，获取token
        token_data = login_response.json()
        print(f"登录成功，获取到token: {token_data.get('access_token')}")
        
        # 使用token访问管理员后台
        headers = {
            'Authorization': f"Bearer {token_data.get('access_token')}"
        }
        admin_response = session.get("http://localhost:8000/static/admin_dashboard.html", headers=headers)
        print(f"管理员后台访问状态码: {admin_response.status_code}")
        
        if admin_response.status_code == 200:
            print("✓ 测试通过: 登录后可以正常访问管理员后台")
        else:
            print("✗ 测试失败: 登录后访问管理员后台失败")
    else:
        print("✗ 测试失败: 登录失败")
    
    # 测试3: 检查重定向循环防护
    print("\n测试3: 检查重定向循环防护")
    # 这里我们模拟一个场景: 登录页面尝试重定向到管理员后台，而管理员后台又尝试重定向到登录页面
    # 我们通过检查是否存在无限重定向来验证防护措施
    session = requests.Session()
    max_redirects = 5
    current_redirects = 0
    url = "http://localhost:8000/static/login.html"
    
    try:
        while current_redirects < max_redirects:
            response = session.get(url, allow_redirects=False)
            print(f"访问 {url} 状态码: {response.status_code}")
            
            if response.status_code in [301, 302]:
                current_redirects += 1
                url = response.headers.get('Location', '')
                if not url.startswith('http'):
                    url = f"http://localhost:8000{url}" if url.startswith('/') else f"http://localhost:8000/{url}"
                print(f"重定向到: {url}")
            else:
                break
        
        if current_redirects >= max_redirects:
            print("✗ 测试失败: 检测到可能的重定向循环")
        else:
            print("✓ 测试通过: 未检测到重定向循环")
    except Exception as e:
        print(f"测试异常: {str(e)}")

if __name__ == "__main__":
    test_admin_dashboard_redirect()