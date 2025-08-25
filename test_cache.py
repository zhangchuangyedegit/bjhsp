#!/usr/bin/env python3
"""
测试admin_dashboard.html的缓存状态
"""
import requests
import time

# 测试URL，添加随机参数防止缓存
url = "http://localhost:8080/static/admin_dashboard.html"

def test_cache():
    print("开始测试admin_dashboard.html的缓存状态...")
    
    # 第一次请求
    print("\n第一次请求:")
    timestamp = str(int(time.time()))
    random_str = str(int(time.time() * 1000))[-6:]
    full_url = f"{url}?t={timestamp}&r={random_str}"
    print(f"请求URL: {full_url}")
    response1 = requests.get(full_url)
    print(f"状态码: {response1.status_code}")
    print(f"响应头:\n{response1.headers}")
    
    # 等待2秒
    time.sleep(2)
    
    # 第二次请求（使用相同的URL）
    print("\n第二次请求（使用相同的URL）:")
    print(f"请求URL: {full_url}")
    response2 = requests.get(full_url)
    print(f"状态码: {response2.status_code}")
    print(f"响应头:\n{response2.headers}")
    
    # 等待2秒
    time.sleep(2)
    
    # 第三次请求（使用新的随机参数）
    print("\n第三次请求（使用新的随机参数）:")
    new_timestamp = str(int(time.time()))
    new_random_str = str(int(time.time() * 1000))[-6:]
    new_full_url = f"{url}?t={new_timestamp}&r={new_random_str}"
    print(f"请求URL: {new_full_url}")
    response3 = requests.get(new_full_url)
    print(f"状态码: {response3.status_code}")
    print(f"响应头:\n{response3.headers}")
    
    # 比较响应内容
    print("\n比较响应内容:")
    if response1.content == response2.content:
        print("✓ 第一次和第二次请求的响应内容相同")
    else:
        print("✗ 第一次和第二次请求的响应内容不同")
    
    if response1.content == response3.content:
        print("✓ 第一次和第三次请求的响应内容相同")
    else:
        print("✗ 第一次和第三次请求的响应内容不同")

if __name__ == "__main__":
    test_cache()