import os
from text_processor import TextVectorizer

# 创建并导出共享的TextVectorizer实例
vectorizer = TextVectorizer()

# 导出其他共享工具或配置
DEEPSEEK_API_KEY = "sk-a6d2da9cbeaf4cf59512a993de770cbd"

# 确保中文显示正常
os.environ['PYTHONIOENCODING'] = 'utf-8'