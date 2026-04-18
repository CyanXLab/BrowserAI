"""
配置文件
"""
import os
from dataclasses import dataclass, field
from typing import Optional
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


@dataclass
class ModelScopeConfig:
    """ModelScope API配置"""
    api_key: str = field(default_factory=lambda: os.getenv("MODELSCOPE_API_KEY", "ms-7151228e-f770-41ee-a2bb-671cfc172340"))
    base_url: str = field(default_factory=lambda: os.getenv("MODELSCOPE_BASE_URL", "https://api-inference.modelscope.cn/v1"))
    model: str = field(default_factory=lambda: os.getenv("MODELSCOPE_MODEL", "Qwen/Qwen3.5-397B-A17B"))
    temperature: float = 0.7
    max_tokens: int = 4096


@dataclass
class BrowserConfig:
    """浏览器配置"""
    headless: bool = field(default_factory=lambda: os.getenv("HEADLESS", "false").lower() == "true")
    slow_mo: int = field(default_factory=lambda: int(os.getenv("SLOW_MO", "100")))
    viewport_width: int = 1280
    viewport_height: int = 720
    use_local_browser: bool = field(default_factory=lambda: os.getenv("USE_LOCAL_BROWSER", "true").lower() == "true")
    local_browser_path: str = field(default_factory=lambda: os.getenv("LOCAL_BROWSER_PATH", ""))


class Config:
    """全局配置（单例模式）"""
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self.MODELSCOPE = ModelScopeConfig()
        self.BROWSER = BrowserConfig()
    
    @classmethod
    def validate(cls) -> bool:
        """验证配置是否有效"""
        cfg = cls()
        if not cfg.MODELSCOPE.api_key:
            print("❌ 错误: MODELSCOPE_API_KEY 未设置")
            print("请在 .env 文件中设置 MODELSCOPE_API_KEY")
            return False
        return True
    
    @classmethod
    def get_instance(cls):
        """获取配置实例"""
        return cls()


# 创建全局配置实例
Config()

# 系统提示词
SYSTEM_PROMPT = """你是BrowserAI，一个智能浏览器助手。你的职责是帮助用户完成网页浏览和自动化任务。

你可以：
1. 与用户进行自然对话，回答问题
2. 控制浏览器执行网页操作（导航、点击、输入、搜索等）
3. 自动分解复杂任务，规划执行步骤

注意：
- 保持回复简洁有用
- 如有执行结果，请告知用户
- 遇到问题时提供清晰的错误说明
- **遇到不确定的问题时可以暂停任务询问用户**
"""

# 版本信息
VERSION = "0.2.0"
APP_NAME = "BrowserAI"

# Edge浏览器默认路径（Windows常用路径）
EDGE_PATHS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Users\{user}\AppData\Local\Microsoft\Edge\Application\msedge.exe",
]

# Chrome浏览器默认路径（备用）
CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Users\{user}\AppData\Local\Google\Chrome\Application\chrome.exe",
]
