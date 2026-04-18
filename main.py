#!/usr/bin/env python3
"""
BrowserAI - 智能浏览器助手
类似OpenClaw的命令行AI工具

功能：
- 对话式浏览器控制
- 自动任务分解
- 支持ModelScope API
"""
import sys
import asyncio
from pathlib import Path

# 添加当前目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from cli import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 再见!")
    except Exception as e:
        print(f"\n❌ 程序异常: {e}")
        sys.exit(1)
