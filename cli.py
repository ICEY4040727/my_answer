import openai
from config import API_CONFIG
from api_client import APIClient


class CLIChatBot:
    def __init__(self):
        self.api_client = APIClient()  # 复用之前的APIClient
        self.conversation_history = []

    def start_chat(self):
        print("命令行聊天机器人已启动（输入 'exit' 退出）")
        while True:
            user_input = input("\n你: ")
            if user_input.lower() == 'exit':
                break

            # 调用API获取回复
            self.conversation_history.append({"role": "user", "content": user_input})
            response = self.api_client.get_response(self.conversation_history)

            print(f"\n助手: {response}")
            self.conversation_history.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    bot = CLIChatBot()
    bot.start_chat()