@echo off
chcp 65001 > nul
cd /d "%~dp0"

REM 检查Python
python --version > nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8+
    exit /b 1
)

REM 检查venv
if not exist "venv" (
    echo [信息] 正在创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

REM 检查依赖
pip show browser-use > nul 2>&1
if errorlevel 1 (
    echo [信息] 正在安装依赖...
    pip install -r requirements.txt
    echo [信息] 安装Playwright浏览器...
    playwright install chromium
)

REM 运行程序
echo [信息] 启动 BrowserAI...
python main.py

pause
