from fastapi import FastAPI
from text_processor import TextVectorizer
import uvicorn

app = FastAPI()

# 初始化文本向量化器
vectorizer = TextVectorizer()

# 测试端点
@app.get("/test-phone-search")
async def test_phone_search(phone: str):
    """
    测试电话号码检索功能
    - **phone**: 要检索的电话号码
    """
    # 向量化查询
    query_vector = vectorizer.vectorize_text(phone)
    
    # 直接调用查询方法
    results = vectorizer.query(phone, n_results=5, similarity_metric="cosine")
    
    return {
        "phone": phone,
        "results_count": len(results),
        "results": results
    }

# 添加测试数据
def add_test_data():
    test_text = "这是一个测试文本，包含电话号码15937098754。这个号码属于某家公司的联系人。"
    vectorizer.vectorize_and_store(test_text, metadata={"source": "test_data.txt"})
    print("测试数据已添加")

if __name__ == "__main__":
    # 添加测试数据
    add_test_data()
    # 启动服务器
    uvicorn.run(app, host="0.0.0.0", port=8002)