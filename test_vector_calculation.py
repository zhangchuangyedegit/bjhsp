from text_processor import TextVectorizer
import json

# 初始化向量器
def test_vector_calculation():
    # 1. 测试基本向量化功能
    vectorizer = TextVectorizer(use_tfidf=False)  # 使用简单词袋模型
    
    # 2. 添加测试数据
    test_text = "这是一个测试文本，包含电话号码15937098754。这个号码属于某家公司的联系人。"
    vectorizer.vectorize_and_store(test_text, metadata={"source": "test_data.txt"})
    
    # 3. 测试词汇表和文档频率
    print("=== 词汇表和文档频率 ===")
    print(f"词汇表包含电话号码: {'15937098754' in vectorizer.vocab}")
    print(f"电话号码文档频率: {vectorizer.document_freq.get('15937098754', 0)}")
    print(f"总文档数: {vectorizer.total_documents}")
    
    # 4. 向量化查询文本
    query_text = "15937098754"
    query_vector = vectorizer.vectorize_text(query_text)
    print("\n=== 查询向量 ===")
    print(f"查询向量: {query_vector}")
    
    # 5. 获取文档向量
    doc_vector = vectorizer.vectors[0]
    print("\n=== 文档向量 ===")
    # 只打印包含电话号码的部分
    phone_in_doc = {k: v for k, v in doc_vector.items() if '15937098754' in k}
    print(f"文档向量中与电话号码相关的部分: {phone_in_doc}")
    
    # 6. 手动计算余弦相似度
    def cosine_similarity(vec1, vec2):
        all_words = set(vec1.keys()).union(set(vec2.keys()))
        dot_product = sum(vec1.get(word, 0) * vec2.get(word, 0) for word in all_words)
        norm1 = sum(vec1.get(word, 0) ** 2 for word in all_words) ** 0.5
        norm2 = sum(vec2.get(word, 0) ** 2 for word in all_words) ** 0.5
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return dot_product / (norm1 * norm2)
    
    manual_similarity = cosine_similarity(query_vector, doc_vector)
    print("\n=== 手动计算余弦相似度 ===")
    print(f"相似度: {manual_similarity:.4f}")
    
    # 7. 使用vectorizer查询
    results = vectorizer.query(query_text, n_results=1, similarity_metric="cosine")
    print("\n=== vectorizer查询结果 ===")
    print(f"查询结果: {json.dumps(results, ensure_ascii=False, indent=2)}")
    
    # 8. 测试TF-IDF模式
    print("\n=== 测试TF-IDF模式 ===")
    tfidf_vectorizer = TextVectorizer(use_tfidf=True)
    tfidf_vectorizer.vectorize_and_store(test_text, metadata={"source": "test_data.txt"})
    tfidf_results = tfidf_vectorizer.query(query_text, n_results=1, similarity_metric="cosine")
    print(f"TF-IDF查询结果: {json.dumps(tfidf_results, ensure_ascii=False, indent=2)}")

if __name__ == "__main__":
    test_vector_calculation()