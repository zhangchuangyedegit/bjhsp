# 环境变量配置指南

## DeepSeek API 配置

### 1. 设置环境变量

#### Windows (PowerShell)
```powershell
# 临时设置（当前会话有效）
$env:DEEPSEEK_API_KEY = "your-actual-api-key-here"

# 永久设置（需要管理员权限）
[Environment]::SetEnvironmentVariable("DEEPSEEK_API_KEY", "your-actual-api-key-here", "User")
```

#### Windows (命令提示符)
```cmd
# 临时设置
set DEEPSEEK_API_KEY=your-actual-api-key-here

# 永久设置
setx DEEPSEEK_API_KEY "your-actual-api-key-here"
```

#### Linux/macOS
```bash
# 临时设置
export DEEPSEEK_API_KEY="your-actual-api-key-here"

# 永久设置（添加到 ~/.bashrc 或 ~/.zshrc）
echo 'export DEEPSEEK_API_KEY="your-actual-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### 2. 使用 .env 文件（推荐）

创建 `.env` 文件（已在 .gitignore 中排除）：
```
DEEPSEEK_API_KEY=your-actual-api-key-here
PYTHONIOENCODING=utf-8
PORT=8005
```

### 3. 验证配置

启动应用后，可以通过管理后台检查API密钥是否正确配置。

### 4. 安全注意事项

- 永远不要将API密钥提交到版本控制系统
- 定期轮换API密钥
- 监控API使用情况和费用
- 在生产环境中使用受限权限的API密钥

### 5. 测试API连接

可以使用以下命令测试API连接：
```python
import os
import requests

api_key = os.getenv('DEEPSEEK_API_KEY')
if api_key:
    print("API密钥已配置")
else:
    print("请设置DEEPSEEK_API_KEY环境变量")
```