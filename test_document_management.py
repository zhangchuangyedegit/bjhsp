import os
import sys
from text_processor import TextVectorizer
from rag_chain import RAGChain

# 初始化向量器
vectorizer = TextVectorizer()
print("向量器初始化完成")
print(f"初始文档数: {len(vectorizer.list_documents())}")

# 测试文档上传
print("\n测试文档上传...")
test_text = "这是一个测试文档，包含电话号码13812345678，属于上海科技发展有限公司。"
test_metadata = {"source": "test_document.txt", "type": "test"}
upload_result = vectorizer.vectorize_and_store(test_text, test_metadata)
print(f"上传结果: {upload_result}")
print(f"上传后文档数: {len(vectorizer.list_documents())}")

# 测试文档列表获取
print("\n测试文档列表获取...")
documents = vectorizer.list_documents()
print(f"文档列表: {documents}")

# 测试文档检索
print("\n测试文档检索...")
query = "13812345678"
results = vectorizer.query(query)
print(f"检索结果: {results}")

# 测试文档删除
print("\n测试文档删除...")
delete_result = vectorizer.delete_document("test_document.txt")
print(f"删除结果: {delete_result}")
print(f"删除后文档数: {len(vectorizer.list_documents())}")

# 测试RAG链
print("\n测试RAG链...")
# 使用一个无效的API密钥，只测试检索部分
deeplseek_api_key = "invalid_key"
rag_chain = RAGChain(deeplseek_api_key, vectorizer)
rag_result = rag_chain.run(query)
print(f"RAG链结果: {rag_result}")