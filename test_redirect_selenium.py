import time
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException

print('=== 使用Selenium测试管理员后台页面重定向 ===')

# 尝试创建浏览器驱动
attempts = 3
for i in range(attempts):
    try:
        # 配置Chrome选项
        chrome_options = Options()
        chrome_options.add_argument('--headless')  # 无头模式
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--no-sandbox')
        
        # 初始化浏览器驱动
        print(f'尝试初始化Chrome驱动 (尝试 {i+1}/{attempts})...')
        driver = webdriver.Chrome(options=chrome_options)
        driver.set_window_size(1920, 1080)
        driver.delete_all_cookies()  # 清除所有cookie
        print('Chrome驱动初始化成功')
        break
    except WebDriverException as e:
        print(f'Chrome驱动初始化失败: {str(e)}')
        if i == attempts - 1:
            print('无法初始化Chrome驱动，尝试使用Firefox...')
            try:
                from selenium.webdriver.firefox.options import Options as FirefoxOptions
                firefox_options = FirefoxOptions()
                firefox_options.add_argument('--headless')
                driver = webdriver.Firefox(options=firefox_options)
                driver.set_window_size(1920, 1080)
                driver.delete_all_cookies()
                print('Firefox驱动初始化成功')
                break
            except WebDriverException as e2:
                print(f'Firefox驱动初始化失败: {str(e2)}')
                print('无法初始化浏览器驱动，请确保已安装Chrome或Firefox浏览器及对应驱动')
                sys.exit(1)

# 测试函数
def test_redirect(driver, test_name, url, expected_redirect_url=None):
    print(f'\n{test_name}')
    driver.get(url)
    time.sleep(3)  # 等待重定向完成
    
    current_url = driver.current_url
    print(f'当前URL: {current_url}')
    
    if expected_redirect_url:
        if expected_redirect_url in current_url:
            print(f'✓ {test_name}通过: 正确重定向到 {expected_redirect_url}')
            return True
        else:
            print(f'✗ {test_name}失败: 未正确重定向')
            print(f'期望URL包含: {expected_redirect_url}')
            print(f'实际URL: {current_url}')
            return False
    else:
        # 检查是否停留在原页面
        if url in current_url:
            print(f'✓ {test_name}通过: 成功访问 {url}')
            return True
        else:
            print(f'✗ {test_name}失败: 被重定向到其他页面')
            print(f'当前URL: {current_url}')
            return False

# 运行测试
try:
    # 测试1: 未登录状态访问管理员后台
    test_redirect(driver, '测试1: 未登录状态访问管理员后台', 
                  'http://localhost:8000/static/admin_dashboard.html', 
                  '/static/login.html')
    
    # 测试2: 模拟登录后访问管理员后台
    print('\n测试2: 模拟登录后访问管理员后台')
    # 清除localStorage和sessionStorage
    driver.execute_script('localStorage.clear(); sessionStorage.clear();')
    
    # 设置登录状态
    driver.execute_script('localStorage.setItem("isLoggedIn", "true");')
    driver.execute_script('localStorage.setItem("username", "admin");')
    print('已设置登录状态')
    
    # 访问管理员后台
    test_redirect(driver, '测试2: 模拟登录后访问管理员后台', 
                  'http://localhost:8000/static/admin_dashboard.html')
    
finally:
    # 关闭浏览器
    driver.quit()
    print('\n测试完成，浏览器已关闭')