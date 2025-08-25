#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试应用启动脚本
"""

import sys
import time
import subprocess
import threading
import requests
import os

def test_import_compatibility():
    """测试导入兼容性"""
    print("🔍 测试模块导入兼容性...")
    
    try:
        # 测试主要模块导入
        import main
        print("✓ main.py 导入成功")
        
        import auth
        print("✓ auth.py 导入成功")
        
        import rag_chain
        print("✓ rag_chain.py 导入成功")
        
        import text_processor
        print("✓ text_processor.py 导入成功")
        
        import utils
        print("✓ utils.py 导入成功")
        
        return True
        
    except Exception as e:
        print(f"❌ 模块导入失败: {e}")
        return False

def start_test_server():
    """启动测试服务器"""
    print("🚀 启动测试服务器...")
    
    try:
        # 启动服务器进程
        process = subprocess.Popen([
            sys.executable, "main.py", "--port", "8005"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8')
        
        # 等待服务器启动
        print("⏳ 等待服务器启动...")
        time.sleep(5)
        
        return process
        
    except Exception as e:
        print(f"❌ 启动服务器失败: {e}")
        return None

def test_server_endpoints(port=8005):
    """测试服务器端点"""
    print("🔍 测试服务器端点...")
    
    base_url = f"http://localhost:{port}"
    
    # 测试根路径
    try:
        response = requests.get(f"{base_url}/", timeout=10)
        if response.status_code == 200:
            print("✓ 根路径访问成功")
        else:
            print(f"⚠️  根路径返回状态码: {response.status_code}")
    except Exception as e:
        print(f"❌ 根路径访问失败: {e}")
        return False
    
    # 测试健康检查（如果存在）
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("✓ 健康检查端点正常")
    except:
        pass  # 健康检查端点可能不存在
    
    return True

def main():
    """主测试函数"""
    print("🧪 应用兼容性和启动测试")
    print("=" * 50)
    
    # 测试模块导入
    if not test_import_compatibility():
        print("❌ 模块导入测试失败，请检查依赖问题")
        return 1
    
    print()
    
    # 启动测试服务器
    server_process = start_test_server()
    if not server_process:
        print("❌ 服务器启动失败")
        return 1
    
    try:
        # 测试服务器端点
        if test_server_endpoints():
            print("✅ 服务器端点测试成功")
        else:
            print("⚠️  服务器端点测试部分失败")
        
        print()
        print("🎯 测试完成!")
        print("服务器正在运行，按 Ctrl+C 停止...")
        print("访问: http://localhost:8005")
        
        # 等待用户中断
        try:
            server_process.wait()
        except KeyboardInterrupt:
            print("\n👋 收到中断信号，正在停止服务器...")
            
    finally:
        # 确保服务器进程被终止
        if server_process:
            server_process.terminate()
            try:
                server_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server_process.kill()
            print("✓ 服务器已停止")
    
    return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)