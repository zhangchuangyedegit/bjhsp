from text_processor import TextVectorizer

# 初始化文本向量化器
vectorizer = TextVectorizer(use_tfidf=False)  # 使用词袋模型进行测试

# 测试文本，包含电话号码
text = '这是一个测试文本，包含电话号码15937098754。这个号码属于某家公司的联系人。'

# 向量化并存储
vectorizer.vectorize_and_store(text, metadata={'source': 'test_phone.txt'})

# 测试查询
print('测试查询电话号码15937098754:')
results = vectorizer.query('15937098754', n_results=5, similarity_metric='cosine')
if results:
    print(f'找到 {len(results)} 个匹配结果:')
    for i, result in enumerate(results):
        print(f'结果 {i+1}: 相似度={result["similarity"]:.4f}, 文本="{result["text"]}"')
else:
    print('未找到匹配结果')

# 测试使用部分号码查询
print('\n测试查询部分号码159370:')
results = vectorizer.query('159370', n_results=5, similarity_metric='cosine')
if results:
    print(f'找到 {len(results)} 个匹配结果:')
    for i, result in enumerate(results):
        print(f'结果 {i+1}: 相似度={result["similarity"]:.4f}, 文本="{result["text"]}"')
else:
    print('未找到匹配结果')

# 打印词汇表，查看电话号码是否被正确处理
print('\n词汇表中的数字:')
digits_in_vocab = [word for word in vectorizer.vocab if word.isdigit()]
print(digits_in_vocab)

# 打印文档频率，查看电话号码的文档频率
print('\n电话号码的文档频率:')
if '15937098754' in vectorizer.document_freq:
    print(f'15937098754: {vectorizer.document_freq["15937098754"]}')
else:
    print('15937098754 不在文档频率中')

# 测试使用BM25相似度
print('\n使用BM25相似度测试:')
results = vectorizer.query('15937098754', n_results=5, similarity_metric='bm25')
if results:
    print(f'找到 {len(results)} 个匹配结果:')
    for i, result in enumerate(results):
        print(f'结果 {i+1}: 相似度={result["similarity"]:.4f}, 文本="{result["text"]}"')
else:
    print('未找到匹配结果')