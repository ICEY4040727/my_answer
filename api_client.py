from config import API_CONFIG
from openai import OpenAI


class APIClient:
    def __init__(self):
        # 初始化客户端配置
        client_config = {
            "api_key": API_CONFIG["api_key"]
        }
        # 添加API基础地址（如果存在）
        if "api_base" in API_CONFIG:
            client_config["base_url"] = API_CONFIG["api_base"]

        # 创建客户端实例
        self.client = OpenAI(**client_config)

        # 保存其他配置参数
        self.model = API_CONFIG["model"]
        self.temperature = API_CONFIG["temperature"]
        self.max_tokens = API_CONFIG["max_tokens"]
        # 这里应该存储初始消息，而不是直接使用API_CONFIG的messages
        self.system_prompt = API_CONFIG.get("messages", [])
        for msg in API_CONFIG.get("messages", []):
            if msg.get("role") == "system":
                self.system_prompt = msg
                break
    def get_response(self, user_input):
        """获取大模型回复"""
        try:
            # 构建消息列表：初始消息 + 用户新消息
            #messages = self.initial_messages.copy()

            messages = [self.system_prompt]  # 首先添加系统提示
            # 添加用户消息
            if isinstance(user_input, dict):
                # 如果是字典格式，直接添加
                messages.append(user_input)
            elif isinstance(user_input, str):
                # 如果是字符串，格式化为用户消息
                messages.append({"role": "user", "content": user_input})
            else:
                return "错误：消息格式不正确，请输入字符串或字典格式"

            print(f"发送给API的消息: {[{'role': msg['role'], 'content': msg['content'][:50] + '...' if len(msg['content']) > 50 else msg['content']} for msg in messages]}")

            # 使用新的API调用方式
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                top_p=API_CONFIG.get("top_p", 0.95),
                frequency_penalty=API_CONFIG.get("frequency_penalty", 0.5),
                presence_penalty=API_CONFIG.get("presence_penalty", 0.3)
            )


            # 调整响应解析方式
            return response.choices[0].message.content

        except Exception as e:
            return f"调用API时出错: {str(e)}"

    # 在APIClient类中添加这个方法
    def get_response_with_history(self, conversation_history):
        """获取大模型回复（使用完整对话历史）"""
        try:
            # 关键修改：系统提示 + 对话历史
            messages = [self.system_prompt]  # 首先添加系统提示
            messages.extend(conversation_history)  # 然后添加对话历史

            print(f"发送给API的完整消息结构:")
            for i, msg in enumerate(messages):
                role = msg.get('role', 'unknown')
                content_preview = msg.get('content', '')[:50] + '...' if msg.get('content') else '无内容'
                print(f"  {i}. [{role}] {content_preview}")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                top_p=API_CONFIG.get("top_p", 0.95),
                frequency_penalty=API_CONFIG.get("frequency_penalty", 0.5),
                presence_penalty=API_CONFIG.get("presence_penalty", 0.3)
            )
            return response.choices[0].message.content

        except Exception as e:
            return f"调用API时出错: {str(e)}"

    @staticmethod
    def format_message(role, content):
        """格式化消息为API需要的格式"""
        return {"role": role, "content": content}

'''
# 方法1：直接传递字符串
client = APIClient()
response = client.get_response("你好")
print(response)

# 方法2：使用format_message方法
formatted_msg = client.format_message("user", "你好")
response = client.get_response(formatted_msg)
print(response)
'''