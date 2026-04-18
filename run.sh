#!/bin/bash

# 进入脚本所在目录
cd "$(dirname "$0")"

# 检查Python
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未找到Python3，请先安装"
    exit 1
fi

# 检查venv
if [ ! -d "venv" ]; then
    echo "[信息] 正在创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 检查依赖
if ! pip show browser-use &> /dev/null; then
    echo "[信息] 正在安装依赖..."
    pip install -r requirements.txt
    echo "[信息] 安装Playwright浏览器..."
    playwright install chromium
fi

# 运行程序
echo "[信息] 启动 BrowserAI..."
python main.py
