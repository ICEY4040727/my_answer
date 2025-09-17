'''import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
from api_client import APIClient
from config import APP_CONFIG


class ChatGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_CONFIG["title"])
        self.root.geometry(APP_CONFIG["geometry"])
        self.root.configure(bg=APP_CONFIG["bg_color"])

        # 初始化API客户端
        self.api_client = APIClient()
        self.conversation_history = []

        # 创建GUI组件
        self.create_widgets()

    def create_widgets(self):
        # 聊天历史显示区域
        self.chat_history = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            width=70,
            height=25,
            font=APP_CONFIG["font"],
            state='disabled'
        )
        self.chat_history.grid(row=0, column=0, padx=10, pady=10, columnspan=2, sticky="nsew")

        # 用户输入区域
        self.user_input = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            width=70,
            height=5,
            font=APP_CONFIG["font"]
        )
        self.user_input.grid(row=1, column=0, padx=10, pady=5, sticky="nsew")

        # 发送按钮
        self.send_button = ttk.Button(
            self.root,
            text="发送",
            command=self.send_message
        )
        self.send_button.grid(row=1, column=1, padx=10, pady=5, sticky="ne")

        # 绑定回车键发送消息
        self.root.bind('<Return>', lambda event: self.send_message())

        # 配置网格布局权重
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=0)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=0)

    def send_message(self):
        # 获取用户输入
        user_text = self.user_input.get("1.0", tk.END).strip()
        if not user_text:
            return

        # 显示用户消息
        self.display_message("你", user_text, "user")

        # 添加到对话历史
        self.conversation_history.append(
            self.api_client.format_message("user", user_text)
        )

        # 清空输入框
        self.user_input.delete("1.0", tk.END)

        # 获取API回复
        self.root.after(100, self.get_bot_response)

    def get_bot_response(self):
        try:
            # 显示"正在输入"提示
            self.display_message("助手", "正在思考...", "bot", is_thinking=True)

            # 获取API回复
            bot_response = self.api_client.get_response(self.conversation_history)

            # 移除"正在输入"提示
            self.chat_history.configure(state='normal')
            self.chat_history.delete("end-2l linestart", "end-1c")
            self.chat_history.configure(state='disabled')

            # 显示API回复
            self.display_message("助手", bot_response, "bot")

            # 添加到对话历史
            self.conversation_history.append(
                self.api_client.format_message("assistant", bot_response)
            )

        except Exception as e:
            self.display_message("系统", f"发生错误: {str(e)}", "system")

    def display_message(self, sender, message, msg_type, is_thinking=False):
        self.chat_history.configure(state='normal')

        # 插入发送者标签
        self.chat_history.insert(tk.END, f"{sender}: ", "sender_tag")
        self.chat_history.tag_config("sender_tag", font=("Arial", 12, "bold"))

        # 插入消息内容
        if msg_type == "user":
            bg_color = APP_CONFIG["user_color"]
        elif msg_type == "bot":
            bg_color = APP_CONFIG["bot_color"]
        else:  # system message
            bg_color = APP_CONFIG["bg_color"]

        # 为消息内容创建标签
        tag_name = f"msg_{len(self.chat_history.tag_names())}"
        self.chat_history.tag_config(tag_name,
                                     background=bg_color,
                                     relief=tk.RIDGE,
                                     borderwidth=1,
                                     lmargin1=10,
                                     lmargin2=10,
                                     rmargin=10,
                                     spacing3=5,
                                     wrap=tk.WORD)

        self.chat_history.insert(tk.END, message + "\n\n", tag_name)

        # 自动滚动到底部
        self.chat_history.see(tk.END)
        self.chat_history.configure(state='disabled')
        # 原 APIClient 类
class APIClient:
    def format_message(self, role, content):
        return {"role": role, "content": content}

    def get_response(self, history):
        # 这里只是模拟一个回应
        last_user_msg = history[-1]["content"]
        return f"你说的是：{last_user_msg}"

'''