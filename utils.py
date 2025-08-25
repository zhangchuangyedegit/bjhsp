import os
from text_processor import TextVectorizer

# 创建并导出共享的TextVectorizer实例
vectorizer = TextVectorizer()

# 导出其他共享工具或配置
# 从环境变量读取DeepSeek API密钥，如果没有设置则使用空字符串
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY', '')

# 确保中文显示正常
os.environ['PYTHONIOENCODING'] = 'utf-8'