# BrowserAI 🤖

> **你只管用嘴说，剩下的交给 AI。**
> 
> AI-Browser 是一款生产级智能浏览器助手。它摒弃了传统自动化繁琐的 DOM 定位与脚本编写，深度集成大语言模型（LLM）。你只需输入自然语言指令，AI 便能**自主分析页面、拆解任务、执行点击与输入**。
> 
> 独创的 **人机协作机制**，让 AI 在遇到登录、验证码等复杂风控场景时主动暂停交由你接管，完美平衡了“自动化效率”与“真人环境安全”。

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

---

### 🎬 它是怎么工作的？(一分钟看懂)

**传统方式 (Playwright 脚本)：**
人类写代码 → 定位按钮ID → 处理等待 → 遇到滑块报错崩溃 ❌

**AI-Browser 方式：**
人类说："帮我去 GitHub 找前5个热门 Python 项目并记录 Star 数"
→ AI 自动打开网页 🌐
→ AI 自己看页面并点击 Trending 🖱️
→ AI 提取数据并总结 ✅
→ 中间遇到登录框？AI 暂停："主人，需要你扫个码" ⏸️

---

## �?核心特�?

### 🧠 智能决策引擎
- **自主分析页面** - 实时获取 DOM 结构、可见元素、页面内�?
- **任务自动分解** - 将复杂任务拆解为可执行步�?
- **自我纠正机制** - 操作失败时智能尝试替代方�?
- **多步骤执�?* - 自动完成复杂的序列化操作

### 🤝 人机协作
- **智能询问系统** - AI 在不确定时主动暂停询问用�?
- **登录检�?* - 自动识别需要登录的场景并等待用户操�?
- **验证码处�?* - 遇到验证码时暂停，由用户完成
- **选择确认** - 关键操作前征求用户意�?

### 🌐 浏览器支�?
- **本地浏览�?* - 使用你的 Edge/Chrome，保�?Cookie 和登录状�?
- **内置浏览�?* - Playwright 内置 Chromium/Firefox/WebKit
- **持久化会�?* - 自动保存浏览数据，下次启动无需重新登录
- **多浏览器切换** - 灵活配置，支持指定浏览器路径

### 💬 自然语言交互
- **对话式任�?* - 用自然语言描述任务，AI 自动理解执行
- **上下文理�?* - 记住对话历史，支持多轮对�?
- **命令模式** - 支持快捷命令�?help, /clear, /interactive 等）

## 🚀 快速开�?

### 1. 环境要求

- Python 3.9 或更高版�?
- Windows 10/11（推荐）�?Linux/macOS
- Edge �?Chrome 浏览器（可选，使用本地浏览器模式时�?

### 2. 安装步骤

```bash
# 克隆或下载项�?
cd browserai

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环�?
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 安装 Playwright 浏览�?
playwright install chromium

# （可选）安装其他浏览器内�?
playwright install firefox
playwright install webkit
```

### 3. 配置环境变量

复制环境变量示例文件�?

```bash
cp .env.example .env
```

编辑 `.env` 文件，配置以下参数：

```bash
# ModelScope API 配置（支持所有openai格式的api）推荐ChatGLM
MODELSCOPE_API_KEY=your_api_key_here
MODELSCOPE_BASE_URL=https://api-inference.modelscope.cn/v1
MODELSCOPE_MODEL=Qwen/Qwen3.5-397B-A17B

# 浏览器配�?
USE_LOCAL_BROWSER=true          # 使用本地浏览器（Edge/Chrome�?
HEADLESS=false                  # 是否无头模式（调试时建议关闭�?
SLOW_MO=100                     # 操作延迟（毫秒），便于观�?
```

### 4. 运行程序

```bash
# 方式 1: 直接运行
python main.py

# 方式 2: 使用启动脚本
# Windows
run.bat
# Linux/macOS
./run.sh
```

## 📖 使用示例

### 基础浏览任务

```
🤖 BrowserAI v0.2.0
智能浏览器助�?· 自主决策 · 人机协作

> 打开百度并搜�?Python 教程，打开第一个结�?
[Step 1] {"action": "navigate", "url": "https://baidu.com"}
结果：导航到 https://baidu.com

[Step 2] {"action": "type", "text": "Python 教程", "submit": true}
结果：输入：Python 教程

[Step 3] {"action": "find_and_click", "keywords": ["Python 教程", "菜鸟教程"]}
结果：找到并点击：Python 教程

🤖 已完成！已为您搜索并打开 Python 教程页面�?
```

### 复杂任务示例

```
> 帮我查看 GitHub 上最火的 Python 项目，并记录�?5 个的 star �?

[Step 1] 导航�?GitHub Trending
[Step 2] 提取页面内容
[Step 3] 分析并记录前 5 个项�?
[Step 4] 总结返回结果

�?已完成！以下�?GitHub 上最火的 5 �?Python 项目�?
1. public-apis/public-apis - 285k stars
2. system-design-primer - 277k stars
3. yt-dlp - 256k stars
...
```

### 人机协作场景

```
> 登录知乎并查看我的收�?

[Step 1] 导航到知�?
⚠️ 检测到可能需要登�?
请在打开的浏览器窗口中完成登录，然后在此输入 "继续"

（用户在浏览器中完成登录操作�?

💬 你的回答：继�?

[Step 2] 等待用户登录后继�?..
[Step 3] 点击"我的"菜单
[Step 4] 点击"收藏"标签

�?已完成！已打开您的知乎收藏页面�?
```

## 🛠�?可用命令

| 命令 | 说明 |
|------|------|
| `/help` | 显示帮助信息 |
| `/quit` | 退出程�?|
| `/clear` | 清除对话历史 |
| `/interactive` | 切换人机协作模式 |
| `/smart` | 切换智能决策模式 |
| `/mode` | 查看当前模式配置 |
| `/browser` | 查看浏览器配�?|

## ⚙️ 配置选项

### 环境变量 (.env)

| 变量�?| 说明 | 默认�?|
|--------|------|--------|
| `MODELSCOPE_API_KEY` | ModelScope API 密钥 | 必填 |
| `MODELSCOPE_BASE_URL` | API 基础 URL | https://api-inference.modelscope.cn/v1 |
| `MODELSCOPE_MODEL` | 使用的模�?| Qwen/Qwen3.5-397B-A17B |
| `USE_LOCAL_BROWSER` | 使用本地浏览�?| true |
| `HEADLESS` | 无头模式 | false |
| `SLOW_MO` | 操作延迟（毫秒） | 100 |
| `LOCAL_BROWSER_PATH` | 手动指定浏览器路�?| 自动检�?|

### 浏览器配置说�?

**使用本地浏览器（推荐）：**
```bash
USE_LOCAL_BROWSER=true
```
- �?保留 Cookie 和登录状�?
- �?使用浏览器插�?
- �?使用保存的密�?
- �?更真实的浏览环境

**使用内置浏览器：**
```bash
USE_LOCAL_BROWSER=false
```
- �?无需安装浏览�?
- �?更干净的测试环�?
- �?每次启动都是全新会话

## 🔧 高级用法

### 1. 自定义浏览器路径

```bash
# �?.env 中指�?
LOCAL_BROWSER_PATH=C:\Program Files\Microsoft\Edge\Application\msedge.exe
```

### 2. 无头模式运行

```bash
HEADLESS=true
```

适合服务器环境或自动化脚本�?

### 3. 调整操作速度

```bash
# 加快操作速度
SLOW_MO=50

# 减慢便于观察
SLOW_MO=500
```

### 4. 修改 AI 模型

```bash
# 使用其他 ModelScope 模型
MODELSCOPE_MODEL=Qwen/Qwen2.5-72B-Instruct
```

## 📁 项目结构

```
browserai/
├── main.py              # 程序入口
├── cli.py               # 命令行交互界�?
├── browser_agent.py     # 智能浏览器代理（核心�?
├── llm_client.py        # LLM API 客户�?
├── config.py            # 配置管理
├── requirements.txt     # Python 依赖
├── .env.example         # 环境变量示例
├── README.md            # 项目文档
└── browser_data/        # 浏览器数据目录（自动生成�?
    └── Default/         # 浏览器配置文件、Cookie �?
```

## 🎯 支持的操作类�?

AI 可以执行以下操作�?

| 操作类型 | 说明 | 示例 |
|----------|------|------|
| `navigate` | 导航�?URL | 打开网站 |
| `search` | 搜索引擎搜索 | 百度/Google/Bing 搜索 |
| `click` | 点击元素 | 点击按钮、链�?|
| `type` | 输入文本 | 填写表单、搜索框 |
| `find_and_click` | 智能查找并点�?| 根据关键词定�?|
| `scroll` | 滚动页面 | 查看页面内容 |
| `wait` | 等待加载 | 等待 AJAX 请求 |
| `screenshot` | 页面截图 | 保存当前页面 |
| `extract` | 提取内容 | 抓取页面文本 |
| `ask_user` | 询问用户 | 需要登�?确认�?|

## �?性能优化

### API 限流防护
- 内置 1 秒延迟，防止触发 API 速率限制
- 智能重试机制，处理临时错�?

### 浏览器优�?
- 持久化上下文，避免重复登�?
- 智能等待，确保元素加载完�?
- 错误恢复，自动尝试替代方�?

## 🐛 常见问题

### 1. API 调用失败

**问题�?* `API 调用失败�?01 Unauthorized`

**解决�?* 检�?`.env` 文件中的 `MODELSCOPE_API_KEY` 是否正确配置�?

### 2. 浏览器启动失�?

**问题�?* `未找到本地浏览器`

**解决�?* 
- 安装 Edge �?Chrome 浏览�?
- 或在 `.env` 中设�?`LOCAL_BROWSER_PATH` 指定路径
- 或设�?`USE_LOCAL_BROWSER=false` 使用内置浏览�?

### 3. 任务执行卡住

**问题�?* AI 在某个步骤反复尝�?

**解决�?*
- �?`Ctrl+C` 中断当前任务
- 使用 `/clear` 清除历史
- 尝试用更明确的描述重新提�?
- 开启人机协作模�?`/interactive`

### 4. Cookie 未保�?

**问题�?* 每次启动都要重新登录

**解决�?*
- 确保 `USE_LOCAL_BROWSER=true`
- 检�?`browser_data/` 目录是否有写入权�?
- 正常退出程序（使用 `/quit` 命令�?

## 📝 更新日志

### v0.2.0 (2026-04-18)
- 🐛 修复 AI 询问调用两次�?bug
- �?增加 API 调用延迟防护�? 秒）防止限�?
- 📝 完善 README 文档
- 🏗�?生产级代码优�?

### v0.1.0
- 🎉 初始版本发布
- 🧠 智能决策引擎
- 🤝 人机协作功能
- 🌐 本地浏览器支�?

## 🤝 贡献

欢迎提交 Issue �?Pull Request�?

## 📄 许可�?

MIT License

## 🙏 致谢

- [ModelScope](https://modelscope.cn/) - 提供强大�?AI 模型 API
- [Playwright](https://playwright.dev/) - 跨浏览器自动化工�?
- [OpenAI Python SDK](https://github.com/openai/openai-python) - API 客户端库

---

**Made with ❤️ by BrowserAI Team**
