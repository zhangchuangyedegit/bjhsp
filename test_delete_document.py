#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
删除文档API测试脚本
诊断删除文档时出现的500错误
"""

import requests
import json
import time
from datetime import datetime

def test_delete_document_api():
    """测试删除文档API并诊断错误"""
    base_url = "http://localhost:8005"
    
    print("🔍 测试删除文档API")
    print("=" * 50)
    
    # 步骤1: 获取认证token
    print("1. 获取认证token...")
    login_data = {
        "username": "admin",
        "password": "admin123"
    }
    
    try:
        response = requests.post(f"{base_url}/token", data=login_data)
        if response.status_code == 200:
            token = response.json().get("access_token")
            print(f"✅ 获取token成功: {token[:20]}...")
        else:
            print(f"❌ 获取token失败: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ 登录请求异常: {e}")
        return
    
    # 步骤2: 获取现有文档列表
    print("\n2. 获取现有文档列表...")
    headers = {"Authorization": f"Bearer {token}"}
    
    try:
        response = requests.get(f"{base_url}/documents", headers=headers)
        if response.status_code == 200:
            documents = response.json().get("documents", [])
            print(f"✅ 获取文档列表成功，共 {len(documents)} 个文档")
            for doc in documents:
                print(f"   - {doc.get('source')} ({doc.get('chunk_count')} 个块)")
        else:
            print(f"❌ 获取文档列表失败: {response.status_code}")
            print(f"响应内容: {response.text}")
            return
    except Exception as e:
        print(f"❌ 获取文档列表异常: {e}")
        return
    
    # 步骤3: 如果没有文档，先上传一个测试文档
    if not documents:
        print("\n3. 上传测试文档...")
        test_content = "这是一个测试文档，用于测试删除功能。"
        files = {"file": ("test_delete.txt", test_content)}
        
        try:
            response = requests.post(f"{base_url}/upload-document/", headers=headers, files=files)
            if response.status_code == 200:
                upload_result = response.json()
                print(f"✅ 测试文档上传成功: {upload_result.get('filename')}")
                
                # 重新获取文档列表
                response = requests.get(f"{base_url}/documents", headers=headers)
                documents = response.json().get("documents", [])
            else:
                print(f"❌ 测试文档上传失败: {response.status_code}")
                print(f"响应内容: {response.text}")
                return
        except Exception as e:
            print(f"❌ 上传测试文档异常: {e}")
            return
    
    # 步骤4: 尝试删除文档
    if documents:
        target_document = documents[0]
        source = target_document.get("source")
        print(f"\n4. 尝试删除文档: {source}")
        
        # 使用URL编码处理source
        import urllib.parse
        encoded_source = urllib.parse.quote(source, safe='')
        delete_url = f"{base_url}/documents/{encoded_source}"
        
        print(f"删除URL: {delete_url}")
        
        try:
            response = requests.delete(delete_url, headers=headers)
            print(f"响应状态码: {response.status_code}")
            print(f"响应头: {dict(response.headers)}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ 删除成功: {result}")
                
                # 验证删除结果
                print("\n5. 验证删除结果...")
                response = requests.get(f"{base_url}/documents", headers=headers)
                if response.status_code == 200:
                    remaining_docs = response.json().get("documents", [])
                    print(f"删除后剩余文档数量: {len(remaining_docs)}")
                    
                    # 检查目标文档是否还存在
                    still_exists = any(doc.get("source") == source for doc in remaining_docs)
                    if still_exists:
                        print(f"⚠️ 文档 {source} 仍然存在！")
                    else:
                        print(f"✅ 文档 {source} 已成功删除")
                        
            elif response.status_code == 404:
                result = response.json()
                print(f"⚠️ 文档未找到: {result}")
                
            elif response.status_code == 500:
                print(f"❌ 服务器内部错误 (500)")
                print(f"响应内容: {response.text}")
                
                # 尝试解析错误信息
                try:
                    error_data = response.json()
                    print(f"错误详情: {error_data}")
                except:
                    print("无法解析错误响应为JSON")
                    
            else:
                print(f"❌ 意外的响应状态码: {response.status_code}")
                print(f"响应内容: {response.text}")
                
        except Exception as e:
            print(f"❌ 删除请求异常: {e}")
            import traceback
            print(f"异常详情: {traceback.format_exc()}")
    
    # 步骤6: 测试直接调用vectorizer的delete_document方法
    print("\n6. 测试直接调用delete_document方法...")
    try:
        # 导入vectorizer
        import sys
        sys.path.append('.')
        from utils import vectorizer
        
        # 获取当前文档列表
        current_docs = vectorizer.list_documents()
        print(f"当前文档数量: {len(current_docs)}")
        
        if current_docs:
            test_source = current_docs[0]["source"]
            print(f"测试删除文档: {test_source}")
            
            # 直接调用delete_document方法
            result = vectorizer.delete_document(test_source)
            print(f"直接调用结果: {result}")
            
            # 检查删除后的状态
            remaining_docs = vectorizer.list_documents()
            print(f"删除后文档数量: {len(remaining_docs)}")
            
        else:
            print("没有文档可供测试")
            
    except Exception as e:
        print(f"❌ 直接调用测试异常: {e}")
        import traceback
        print(f"异常详情: {traceback.format_exc()}")

if __name__ == "__main__":
    test_delete_document_api()