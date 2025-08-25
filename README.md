# 智能文本处理与RAG查询系统 (bjhsp)

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

一个功能完善的企业级文本处理和检索增强生成(RAG)系统，提供文件上传解析、文本向量化、智能查询、用户认证管理以及多实例部署功能。本系统采用FastAPI构建，支持多种文档格式，具备完善的权限管理和API限流机制，适合企业级应用场景。

## 🌟 功能特点

### 📄 文档处理
- **多格式支持**: TXT、PDF、Word文档上传解析
- **智能切块**: 文本自动切块处理，支持语义分割
- **统计分析**: 文件行数、单词数、字符数统计
- **元数据管理**: 完整的文档元数据存储和管理

### 🧠 智能检索
- **向量化存储**: 使用SentenceTransformers进行文本向量化
- **多种相似度算法**: 支持余弦相似度、BM25等检索算法
- **RAG查询**: 检索增强生成，结合外部知识库进行智能问答
- **查询扩展**: 智能查询词扩展，提高检索召回率

### 👥 用户管理
- **多角色权限**: 管理员、普通用户角色权限控制
- **JWT认证**: 安全的用户认证和授权机制
- **会话管理**: 支持多轮对话和会话历史记录
- **密码加密**: 使用bcrypt进行安全密码存储

### 🚀 性能优化
- **API限流**: 基于角色的智能限流机制
- **负载均衡**: Nginx多实例负载均衡支持
- **缓存策略**: Redis分布式缓存支持(可选)
- **向量检索优化**: 分层检索策略，高效查询

### 🔧 管理工具
- **管理员后台**: 完整的Web管理界面
- **日志管理**: 系统日志记录和查看
- **用户管理**: 用户创建、编辑、删除
- **系统监控**: 实时系统状态监控

## 🏗️ 技术架构

### 核心技术栈
- **后端框架**: FastAPI 0.104.1 (异步Web框架)
- **ASGI服务器**: Uvicorn 0.24.0+ (高性能异步服务器)
- **机器学习**: SentenceTransformers 2.2.2 (文本嵌入)
- **认证**: python-jose 3.3.0 + passlib 1.7.4 (JWT + 密码加密)
- **限流**: slowapi 0.1.8 + limits 3.6.0 (API限流)
- **负载均衡**: Nginx (反向代理和负载均衡)
- **缓存**: Redis (可选，分布式缓存)

### 支持的数据库
- **内存存储**: 默认轻量级存储方案
- **向量数据库**: Chroma、Milvus、FAISS、Pinecone等

## 📁 项目结构

```
bjhsp/
├── 📚 核心业务模块
│   ├── main.py                    # FastAPI主应用入口
│   ├── auth.py                    # 用户认证授权系统
│   ├── rag_chain.py               # RAG检索增强生成链
│   ├── text_processor.py          # 文本向量化处理器
│   ├── admin.py                   # 管理员后台功能
│   ├── document_parser.py         # 文档解析器
│   ├── session_manager.py         # 会话管理器
│   ├── rate_limiter.py            # API限流控制
│   └── utils.py                   # 工具函数
│
├── 🌐 前端界面
│   ├── index.html                 # 主页面界面
│   └── static/
│       ├── admin_dashboard.html   # 管理员仪表板
│       ├── login.html             # 用户登录页面
│       ├── manual_test.html       # 手动测试页面
│       └── js/
│           └── script.js          # 前端JavaScript逻辑
│
├── 🚀 启动脚本
│   ├── start.bat                  # 基础启动脚本
│   ├── start_app.bat              # 应用启动脚本
│   ├── start_services.bat         # 多服务启动脚本
│   ├── start_services.ps1         # PowerShell多服务启动
│   ├── start_instances.ps1        # PowerShell多实例启动
│   └── start_utf8.bat             # UTF-8编码启动脚本
│
├── ⚙️ 配置文件
│   ├── requirements.txt           # Python依赖包清单
│   ├── nginx.conf                 # Nginx负载均衡配置
│   └── compatibility_config.py    # 兼容性配置文件
│
├── 🧪 测试模块
│   ├── detailed_test.py           # 详细功能测试
│   ├── test_delete_document.py    # 文档删除功能测试
│   ├── test_login.py              # 登录功能测试
│   ├── detailed_rag_test.py       # RAG详细测试
│   ├── test_vectorizer.py         # 向量化器测试
│   └── ...(更多测试文件)
│
├── 🔧 维护工具
│   ├── monitor_terminal_errors.py         # 终端错误监控
│   ├── clean_incompatible_extensions.py   # 清理不兼容扩展
│   ├── python313_compatibility_check.py   # Python兼容性检查
│   └── server_with_no_cache.py           # 无缓存服务器版本
│
├── 📊 日志和报告
│   ├── app.log                    # 应用日志文件
│   ├── error_report.json          # 错误报告
│   └── *.md                       # 各种分析报告文档
│
└── 📖 项目文档
    ├── README.md                   # 项目说明文档
    ├── 删除文档500错误解决方案.md    # 错误解决方案
    ├── 最终错误分析报告.md          # 错误分析报告
    ├── 清理和兼容性修复报告.md      # 修复报告
    └── 终端错误检测报告.md          # 检测报告
```

## 🚀 快速开始

### 环境要求
- **Python**: 3.7+ (推荐3.9+，支持3.13)
- **内存**: 最少2GB RAM
- **硬盘**: 500MB可用空间
- **操作系统**: Windows/Linux/macOS
- **可选工具**: Git、Nginx、Redis

### 安装步骤

#### 1. 获取项目代码
```bash
# 方式1: Git克隆
git clone https://github.com/zhangchuangyedegit/bjhsp.git
cd bjhsp

# 方式2: 直接下载并解压
# 下载项目压缩包并解压到bjhsp目录
```

#### 2. 安装Python依赖
```bash
# 安装项目依赖
pip install -r requirements.txt

# 对于Python 3.13，可能需要特定NumPy版本
pip install "numpy>=1.25.0,<1.27.0" --force-reinstall
```

#### 3. 启动应用

**单实例启动 (推荐新手)**
```bash
# Windows
start.bat

# 或手动启动
python main.py --port 8005
```

**多实例负载均衡启动**
```bash
# Windows批处理
start_services.bat

# PowerShell脚本
.\start_instances.ps1
```

#### 4. 访问系统
- **主应用**: http://localhost:8005
- **管理后台**: http://localhost:8005/static/admin_dashboard.html
- **API文档**: http://localhost:8005/docs
- **负载均衡**: http://localhost (需要Nginx)

### 默认登录信息
- **管理员**: admin / admin123
- **普通用户**: admin / admin123

> ⚠️ **安全提示**: 首次登录后请立即修改默认密码！

## 📚 API接口文档

### 认证机制
系统采用JWT Bearer Token认证：
```
Authorization: Bearer <access_token>
```

### 核心接口

#### 🔑 认证登录
```http
POST /token
请求: username=admin&password=admin123
响应: {"access_token": "...", "token_type": "bearer"}
```

#### 📄 上传文档
```http
POST /upload-document/
认证: 需要 (user:write权限)
请求: multipart/form-data 文件
响应: 文档解析结果 + 向量化信息
```

#### 🧠 RAG查询
```http
POST /rag-query
认证: 需要 (user:read权限)
请求: {"query": "问题内容"}
响应: {"answer": "智能答案", "references": [...]}
```

#### 📁 文档管理
```http
GET /list-documents        # 获取文档列表
DELETE /delete-document/{filename}  # 删除文档
```

#### 👥 管理员接口
```http
GET /admin/users          # 用户管理
GET /admin/logs           # 系统日志
```

详细API文档请访问: http://localhost:8005/docs

## 💻 使用示例

### 快速体验
1. 启动应用: `start.bat`
2. 访问主页: http://localhost:8005
3. 登录系统: admin / admin123
4. 上传文档: 点击"上传文档"按钮
5. 智能查询: 在查询框输入问题

### Python客户端示例
```python
import requests

# 登录获取token
auth_response = requests.post(
    "http://localhost:8005/token",
    data={"username": "admin", "password": "admin123"}
)
token = auth_response.json()["access_token"]
headers = {"Authorization": f"Bearer {token}"}

# 上传文档
with open("document.txt", "rb") as f:
    upload_response = requests.post(
        "http://localhost:8005/upload-document/",
        headers=headers,
        files={"file": f}
    )

# RAG查询
query_response = requests.post(
    "http://localhost:8005/rag-query",
    headers=headers,
    json={"query": "请总结文档内容"}
)
print(query_response.json()["answer"])
```

## 🔧 配置说明

### 环境变量
系统支持以下环境变量配置:
```bash
DEEPSEEK_API_KEY=your-api-key    # DeepSeek API密钥
PYTHONIOENCODING=utf-8           # Python IO编码
PORT=8005                        # 服务端口
WORKERS=1                        # 工作进程数
```

### 限流规则配置
在[`rate_limiter.py`](rate_limiter.py)中调整:
```python
RATE_LIMITS = {
    "admin": "100/minute",
    "user": "30/minute", 
    "anonymous": "10/minute"
}
```

### 向量数据库配置
支持多种向量存储方案:
- **内存存储**: 默认配置，适合开发测试
- **Chroma**: 本地向量数据库
- **Milvus**: 企业级向量数据库
- **FAISS**: Facebook AI向量检索库
- **Pinecone**: 云端向量数据库

## ⚠️ 故障排除

### 常见问题

#### 1. 服务无法启动
```bash
# 检查Python版本
python --version  # 需要 3.7+

# 检查依赖安装
pip install -r requirements.txt

# 检查端口占用
netstat -ano | findstr :8005
```

#### 2. 上传文件失败
- 确认文件格式: 支持TXT/PDF/Word
- 检查文件大小: 默认限制10MB
- 检查文件权限: 确保文件可读

#### 3. 查询无结果
- 确认已上传相关文档
- 尝试不同的查询关键词
- 检查向量存储状态

#### 4. Nginx启动失败
- 检查[`nginx.conf`](nginx.conf)配置
- 确认80端口未被占用
- 检查Nginx安装状态

### 监控工具
项目提供了多个监控工具:
- [`monitor_terminal_errors.py`](monitor_terminal_errors.py) - 终端错误监控
- [`python313_compatibility_check.py`](python313_compatibility_check.py) - 兼容性检查
- [`clean_incompatible_extensions.py`](clean_incompatible_extensions.py) - 清理不兼容扩展

### 日志查看
系统日志保存在[`app.log`](app.log)文件中，可查看系统运行状态和错误信息。
- 负载均衡策略: 在`nginx.conf`文件中修改
- 模型配置: 在`utils.py`文件中设置嵌入模型参数
- 服务器配置: 在`main.py`中调整应用设置

### 环境变量
系统支持以下环境变量配置:
- `DEEPSEEK_API_KEY`: DeepSeek API密钥
- `PYTHONIOENCODING`: Python IO编码，默认为utf-8
- `PORT`: 服务端口，默认为8000
- `WORKERS`: 工作进程数，默认为1

## 向量存储说明
本项目采用内存存储和向量数据库两种方式存储文本向量:
1. 内存存储: 轻量级存储，适合开发和测试环境
2. 向量数据库: 支持配置外部向量数据库(如Chroma、Milvus等)

### 内存存储
默认情况下，系统使用`text_processor.py`中的`TextVectorizer`类实现内存存储，适合小规模数据和快速原型开发。

### 外部向量数据库配置
如需使用外部向量数据库，可在`utils.py`中修改向量存储配置。支持的向量数据库包括:
- Chroma
- Milvus
- FAISS
- Pinecone

详细配置说明请参考`检索策略优化指南.md`。

## API接口说明

### 根路由
- 路径: `/`
- 方法: `GET`
- 描述: 返回应用主页

### 文件上传接口
- 路径: `/upload-txt/`
- 方法: `POST`
- 描述: 上传TXT文件并解析其内容，同时将文本向量化并存储到向量数据库
- 请求参数: `file` (TXT文件)
- 响应示例:
```json
{
  "filename": "test.txt",
  "line_count": 3,
  "word_count": 12,
  "char_count": 66,
  "preview": "这是一个测试文件。\n用于测试TXT文件上传和解析接口。\n这是第三行。",
  "vectorization": {
    "success": true,
    "message": "成功存储 1 个文本块到Chroma数据库",
    "chunk_count": 1,
    "collection_name": "text_chunks"
  }
}
```

### 文本处理接口
- 路径: `/process-text`
- 方法: `POST`
- 描述: 处理文本并存储到向量数据库
- 请求体: 
```json
{
  "text": "要处理的文本内容",
  "metadata": {"key": "value"}  // 可选的元数据
}
```
- 响应示例:
```json
{
  "success": true,
  "message": "成功存储 1 个文本块到Chroma数据库",
  "chunk_count": 1,
  "collection_name": "text_chunks"
}
```

### RAG查询接口
- 路径: `/rag-query`
- 方法: `POST`
- 描述: 基于存储的向量数据进行检索增强生成查询
- 请求体: 
```json
{
  "query": "查询内容",
  "session_id": "可选的会话ID"
}
```
- 响应示例:
```json
{
  "answer": "查询答案",
  "references": [
    {
      "id": "chunk_id",
      "content": "相关文本内容",
      "metadata": {}
    }
  ],
  "session_id": "当前会话ID"
}
```

### 认证接口
- 路径: `/token`
- 方法: `POST`
- 描述: 获取访问令牌
- 请求体: 
```json
{
  "username": "用户名",
  "password": "密码"
}
```
- 响应示例: 
```json
{
  "access_token": "jwt_token",
  "token_type": "bearer"
}
```

- 路径: `/register`
- 方法: `POST`
- 描述: 注册新用户
- 请求体: 
```json
{
  "username": "用户名",
  "email": "邮箱",
  "password": "密码",
  "role": "角色(admin/user)" // 可选，默认为user
}
```
- 响应示例: 
```json
{
  "success": true,
  "message": "用户注册成功",
  "user_id": "用户ID"
}
```

### 文档管理接口
- 路径: `/list-documents`
- 方法: `GET`
- 描述: 列出所有文档
- 响应示例: 
```json
{
  "documents": [
    {
      "id": "文档ID",
      "filename": "文件名",
      "upload_time": "上传时间",
      "chunk_count": 5
    }
  ],
  "total": 1
}
```

- 路径: `/delete-document/{document_id}`
- 方法: `DELETE`
- 描述: 删除指定文档
- 响应示例: 
```json
{
  "success": true,
  "message": "文档删除成功"
}
```

### 管理员接口
- 路径: `/admin/users`
- 方法: `GET`
- 描述: 获取所有用户列表
- 响应示例: 
```json
{
  "users": [
    {
      "id": "用户ID",
      "username": "用户名",
      "email": "邮箱",
      "role": "角色",
      "created_at": "创建时间"
    }
  ],
  "total": 2
}
```

- 路径: `/admin/logs`
- 方法: `GET`
- 描述: 获取系统日志
- 响应示例: 
```json
{
  "logs": [
    {
      "timestamp": "时间戳",
      "level": "日志级别",
      "message": "日志信息",
      "user_id": "用户ID"
    }
  ],
  "total": 10
}
```

## 使用示例
### 上传文档
1. 访问系统主页: http://localhost:8005
2. 点击"上传文档"按钮
3. 选择要上传的TXT文件
4. 点击"上传"按钮

### 进行RAG查询
1. 在主页的查询框中输入问题
2. 点击"查询"按钮
3. 查看查询结果和相关文档引用

### 管理员操作
1. 访问管理后台: http://localhost:8005/static/admin_dashboard.html
2. 使用管理员账户登录
3. 管理用户、查看日志和系统统计信息

## ⚠️ 故障排除

### 常见问题
1. **服务无法启动**
   - 检查Python版本: `python --version` (需要 3.7+)
   - 安装依赖: `pip install -r requirements.txt`
   - 检查端口占用: `netstat -ano | findstr :8005`

2. **上传文件失败**
   - 支持格式: TXT/PDF/Word
   - 文件大小限制: 10MB
   - 检查文件权限

3. **查询无结果**
   - 确认已上传相关文档
   - 调整查询关键词
   - 检查向量存储状态

4. **Nginx启动失败**
   - 检查`nginx.conf`配置
   - 确认80端口未被占用

### 监控工具
- [`monitor_terminal_errors.py`](monitor_terminal_errors.py) - 终端错误监控
- [`python313_compatibility_check.py`](python313_compatibility_check.py) - 兼容性检查
- [`clean_incompatible_extensions.py`](clean_incompatible_extensions.py) - 清理不兼容扩展

### 日志查看
系统日志保存在[`app.log`](app.log)文件中。

## 🚀 扩展建议

### 生产环境优化
1. **数据库升级**: 替换为企业级向量数据库 (Milvus/Pinecone)
2. **模型集成**: 支持更多嵌入模型和LLM模型
3. **安全加强**: HTTPS、CORS配置、输入验证
4. **性能监控**: 集成Prometheus和Grafana

### 功能扩展
1. **多语言支持**: 国际化支持
2. **文档格式**: 扩展支持Excel、PPT、图片OCR
3. **用户反馈**: 查询结果评分机制
4. **批量处理**: 批量文档上传和处理

## 🤝 贡献指南

欢迎为项目贡献代码！

### 开发流程
1. Fork 项目
2. 创建功能分支
3. 提交修改
4. 创建 Pull Request

### 代码规范
- 遵循PEP 8 Python编码规范
- 添加适当的注释和文档
- 编写单元测试覆盖新功能

## 📜 相关文档

- [API详细文档](http://localhost:8005/docs) - 在线交互式API文档
- [删除文档500错误解决方案.md](删除文档500错误解决方案.md) - 问题解决方案
- [最终错误分析报告.md](最终错误分析报告.md) - 系统健康报告
- [清理和兼容性修复报告.md](清理和兼容性修复报告.md) - 兼容性修复记录
- [终端错误检测报告.md](终端错误检测报告.md) - 错误监控报告

## 📋 许可证

本项目采用 **MIT 许可证**。

- ✅ 免费使用、修改和分发
- ✅ 允许商业和私有使用
- 📝 需保留原始版权声明

---

<div align="center">

### ✨ 感谢使用 bjhsp 智能文本处理系统！✨

如果这个项目对您有帮助，请给我们一个 ⭐️ **Star**！

[![GitHub stars](https://img.shields.io/github/stars/zhangchuangyedegit/bjhsp.svg?style=social&label=Star)](https://github.com/zhangchuangyedegit/bjhsp)
[![GitHub forks](https://img.shields.io/github/forks/zhangchuangyedegit/bjhsp.svg?style=social&label=Fork)](https://github.com/zhangchuangyedegit/bjhsp)

</div>