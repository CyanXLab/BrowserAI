# BrowserAI 更新日志

## [0.2.3] - 2026-04-18

### 🐛 Bug 修复
- **修复自然语言任务识别问题**
  - 问题：用户输入"看看他的推特"等自然语言没有被识别为浏览器任务
  - 原因：`is_browser_task()` 的关键词列表不够全面
  - 解决：扩充关键词列表，添加更多自然语言关键词：
    - 动作词："看看"、"瞧瞧"、"去"、"帮我"、"查"、"找"、"搜"
    - 平台词："twitter"、"推特"、"微博"、"facebook"、"instagram"
    - 目标词："账号"、"社交媒体"、"信息"、"资料"、"主页"、"博客"

### 🎯 功能改进
- **提升自然语言理解能力**
  - 支持更多口语化的任务描述
  - 减少用户需要使用特定关键词的限制
  - 更智能的任务识别机制

## [0.2.2] - 2026-04-18 (紧急修复 #2)

### 🐛 Bug 修复（彻底解决）
- **彻底修复 AI 询问重复显示的问题**
  - 发现第 5 个根本原因：**`execute_action()` 和 `run_task()` 都在调用 `ask_callback`**
  - 问题流程：
    1. `run_task()` 调用 `execute_action(action)`
    2. `execute_action()` 中发现 `action_type == "ask_user"`，调用 `ask_callback`（第 1 次）
    3. 返回结果后，`run_task()` 又检查 `action.get("action") == "ask_user"`，再次调用 `ask_callback`（第 2 次）
  - **最终解决方案**：
    - ✅ 在 `execute_action()` 中不调用 `ask_callback`，只返回提示信息
    - ✅ 在 `run_task()` 中集中处理所有 `ask_user` 逻辑
    - ✅ 确保只调用一次，避免任何重复

### 📝 架构改进
- **统一询问处理流程**
  - 所有用户询问都在 `run_task()` 的主循环中处理
  - `execute_action()` 只负责执行操作，不处理交互逻辑
  - 清晰的职责分离，避免重复调用

## [0.2.1] - 2026-04-18 (紧急修复)

### 🐛 Bug 修复（关键）
- **彻底修复 AI 询问调用两次的问题**
  - 发现第 4 个原因：存在两个独立的询问机制会同时触发
    1. `llm_client.chat()` 自动添加消息
    2. `browser_agent.run_task()` 也手动管理消息
    3. JSON 序列化中文乱码影响上下文
    4. **自动登录检测** (`_detect_login_required`) + **AI 决策询问** (`ask_user`) 双重触发
  - 解决方案：
    - ✅ 移除自动登录检测逻辑（让 AI 通过分析页面自己决定）
    - ✅ 使用 `auto_add_message=False` 避免重复添加消息
    - ✅ 添加 `ensure_ascii=False` 支持中文
    - ✅ 添加完善的降级处理

- **修复 API NoneType 错误**
  - 添加响应有效性检查（检查 response、choices、message 是否为 None）
  - 防止 API 返回异常时导致程序崩溃
  - 提供清晰的错误提示

### ⚡ 性能优化
- **增加 API 调用延迟防护**
  - 在每次 LLM 调用前添加 1 秒延迟 (`asyncio.sleep(1)`)
  - 防止触发 ModelScope API 的速率限制
  - 提高请求稳定性

### 📝 文档完善
- **全面重写 README.md**
  - 添加徽章（Python 版本、License）
  - 完善核心特性说明
  - 详细的安装步骤和配置说明
  - 丰富的使用示例
  - 完整的命令列表
  - 配置选项表格
  - 高级用法指南
  - 常见问题解答 (FAQ)
  - 项目结构说明
  - 支持的操作类型表格
  - 性能优化说明
  - 更新日志

### 🏗️ 代码质量提升
- 改进代码注释和文档字符串
- 优化错误处理
- 提升代码可读性和可维护性
- 生产级代码结构

### 🔧 技术改进
- `llm_client.py`: 添加 `auto_add_message` 参数，允许调用方控制消息历史管理
- `browser_agent.py`: 在 `run_task()` 中使用 `auto_add_message=False` 避免重复调用
- `browser_agent.py`: 添加 1 秒延迟防止 API 限速
- 清理临时文件和备份

---

## [0.1.0] - 初始版本

### ✨ 核心功能
- 智能浏览器代理
- 自主任务分解
- 人机协作模式
- 本地浏览器支持
- 持久化会话管理
- 自然语言交互

### 🛠️ 技术栈
- Python 3.9+
- Playwright (浏览器自动化)
- ModelScope API (AI 模型)
- OpenAI SDK (API 客户端)
- Rich (终端美化)
- Prompt Toolkit (交互式输入)
