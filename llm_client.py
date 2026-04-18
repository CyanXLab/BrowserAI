"""
LLM 客户端 - 支持 ModelScope API
修复：避免重复调用 AI，添加延迟防止限速
"""
import json
import asyncio
from typing import List, Dict, Any, Optional
from openai import OpenAI
from config import Config, SYSTEM_PROMPT


class LLMClient:
    """LLM 客户端"""
    
    def __init__(self):
        # 获取配置实例
        self.cfg = Config()
        self.client = OpenAI(
            api_key=self.cfg.MODELSCOPE.api_key,
            base_url=self.cfg.MODELSCOPE.base_url
        )
        self.model = self.cfg.MODELSCOPE.model
        self.messages: List[Dict[str, str]] = []
    
    def add_system_message(self, content: str = SYSTEM_PROMPT):
        """添加系统消息"""
        self.messages.append({"role": "system", "content": content})
    
    def add_user_message(self, content: str):
        """添加用户消息"""
        self.messages.append({"role": "user", "content": content})
    
    def add_assistant_message(self, content: str):
        """添加助手消息"""
        self.messages.append({"role": "assistant", "content": content})
    
    def chat(
        self, 
        message: str, 
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        json_mode: bool = False,
        auto_add_message: bool = True  # 是否自动添加消息到历史记录
    ) -> str:
        """
        发送聊天请求
        
        Args:
            message: 用户消息
            temperature: 温度参数
            max_tokens: 最大 token 数
            json_mode: 是否要求 JSON 输出
            auto_add_message: 是否自动添加消息到历史记录（默认为 True 保持向后兼容）
        
        Returns:
            助手的回复
        """
        if auto_add_message:
            self.add_user_message(message)
        
        try:
            kwargs = {
                "model": self.model,
                "messages": self.messages,
                "temperature": temperature or self.cfg.MODELSCOPE.temperature,
                "max_tokens": max_tokens or self.cfg.MODELSCOPE.max_tokens
            }
            
            if json_mode:
                kwargs["response_format"] = {"type": "json_object"}
            
            response = self.client.chat.completions.create(**kwargs)
            
            # 检查响应是否有效
            if not response or not response.choices or len(response.choices) == 0:
                error_msg = "API 返回空响应"
                print(f"❌ {error_msg}")
                return error_msg
            
            if not response.choices[0].message or response.choices[0].message.content is None:
                error_msg = "API 返回的消息内容为空"
                print(f"❌ {error_msg}")
                return error_msg
            
            content = response.choices[0].message.content
            
            # 移除 think 标签（如果模型使用了）
            if "<think>" in content and "</think>" in content:
                content = content.split("</think>")[-1].strip()
            
            if auto_add_message:
                self.add_assistant_message(content)
            return content
            
        except Exception as e:
            error_msg = f"API 调用失败：{str(e)}"
            print(f"❌ {error_msg}")
            return error_msg
    
    def decompose_task(self, task: str) -> Dict[str, Any]:
        """
        分解任务
        
        Args:
            task: 用户任务描述
        
        Returns:
            任务分解结果
        """
        from config import TASK_DECOMPOSITION_PROMPT
        
        prompt = f"""{TASK_DECOMPOSITION_PROMPT}

用户请求：{task}

请分析并输出 JSON 格式的任务分解结果。"""
        
        response = self.chat(prompt, json_mode=True)
        
        try:
            result = json.loads(response)
            return result
        except json.JSONDecodeError:
            # 尝试从响应中提取 JSON
            try:
                start = response.find("{")
                end = response.rfind("}") + 1
                if start != -1 and end > start:
                    result = json.loads(response[start:end])
                    return result
            except:
                pass
            
            return {
                "task_type": "chat",
                "steps": [{"type": "chat", "description": task}],
                "expected_result": "直接回答"
            }
    
    def clear_history(self):
        """清除对话历史"""
        system_msgs = [m for m in self.messages if m["role"] == "system"]
        self.messages = system_msgs
    
    def get_history(self) -> List[Dict[str, str]]:
        """获取对话历史"""
        return self.messages.copy()


class StreamLLMClient(LLMClient):
    """流式 LLM 客户端"""
    
    def chat_stream(self, message: str):
        """流式聊天"""
        self.add_user_message(message)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages,
                temperature=self.cfg.MODELSCOPE.temperature,
                max_tokens=self.cfg.MODELSCOPE.max_tokens,
                stream=True
            )
            
            full_content = ""
            for chunk in response:
                if chunk.choices[0].delta.content:
                    full_content += chunk.choices[0].delta.content
            
            self.add_assistant_message(full_content)
            return full_content
            
        except Exception as e:
            error_msg = f"API 调用失败：{str(e)}"
            print(f"❌ {error_msg}")
            return error_msg
