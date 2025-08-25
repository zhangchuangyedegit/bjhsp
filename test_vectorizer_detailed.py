from text_processor import TextVectorizer
import re

# 测试文本预处理
def test_preprocess_text():
    vectorizer = TextVectorizer()
    text = '这是一个测试文本，包含电话号码15937098754。'
    processed = vectorizer.preprocess_text(text)
    print(f'预处理结果: {processed}')
    assert '15937098754' in processed, '电话号码未被正确保留'

# 测试文档频率更新
def test_document_freq():
    vectorizer = TextVectorizer()
    text = '这是一个测试文本，包含电话号码15937098754。'
    vectorizer.vectorize_and_store(text, metadata={'source': 'test_doc_freq.txt'})
    
    print(f'词汇表: {vectorizer.vocab}')
    print(f'文档频率: {vectorizer.document_freq}')
    print(f'总文档数: {vectorizer.total_documents}')
    
    assert '15937098754' in vectorizer.vocab, '电话号码未在词汇表中'
    assert '15937098754' in vectorizer.document_freq, '电话号码文档频率未更新'
    assert vectorizer.document_freq['15937098754'] == 1, '文档频率更新不正确'

# 测试相似度计算
def test_similarity():
    vectorizer = TextVectorizer(use_tfidf=False)
    text = '这是一个测试文本，包含电话号码15937098754。'
    vectorizer.vectorize_and_store(text, metadata={'source': 'test_similarity.txt'})
    
    # 向量化查询文本
    query_vector = vectorizer.vectorize_text('15937098754')
    print(f'查询向量: {query_vector}')
    
    # 获取文档向量
    doc_vector = vectorizer.vectors[0]
    print(f'文档向量: {doc_vector}')
    
    # 计算余弦相似度
    cosine_sim = vectorizer._cosine_similarity(query_vector, doc_vector)
    print(f'余弦相似度: {cosine_sim}')
    
    # 计算BM25相似度
    bm25_sim = vectorizer._bm25_similarity(query_vector, doc_vector)
    print(f'BM25相似度: {bm25_sim}')
    
    assert cosine_sim > 0, '余弦相似度计算错误'
    assert bm25_sim > 0, 'BM25相似度计算错误'

# 运行测试
if __name__ == '__main__':
    print('测试文本预处理:')
    test_preprocess_text()
    print('\n测试文档频率更新:')
    test_document_freq()
    print('\n测试相似度计算:')
    test_similarity()
    print('\n所有测试完成!')