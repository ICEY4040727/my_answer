import streamlit as st
from api_client import APIClient
import streamlit as st
from api_client import APIClient
import time

# Streamlit 应用配置
APP_CONFIG = {
    "title": "虚拟空间的一角",
    "font": ("Arial", 14),
    "user_color": "#DCF8C6",  # 用户消息背景色
    "bot_color": "#F1F0F0",  # 机器人消息背景色
    "bg_color": "#FFFFFF",  # 页面背景色
    #"avatar_user": "👤",  # 用户头像
    #"avatar_bot": "🤖"  # 机器人头像
}


def initialize_session_state():
    """初始化会话状态"""
    if "api_client" not in st.session_state:
        st.session_state.api_client = APIClient()
    if "conversation" not in st.session_state:
        st.session_state.conversation = []
    if "input_key" not in st.session_state:
        st.session_state.input_key = 0


def display_chat_messages():
    """显示聊天消息"""
    st.markdown("---")
    st.markdown("###  对话中")

    for i, msg in enumerate(st.session_state.conversation):
        if msg["role"] == "user":
            # 用户消息样式
            with st.chat_message("user"):
                st.markdown(msg["content"])
        else:
            # 机器人消息样式
            with st.chat_message("assistant"):
                st.markdown(msg["content"])


def handle_user_input():
    """处理用户输入"""
    # 使用chat_input获得更流畅的体验
    user_input = st.chat_input("请输入您的消息...", key=f"input_{st.session_state.input_key}")

    if user_input:
        # 立即显示用户消息
        with st.chat_message("user"):
            st.markdown(user_input)

        # 添加到对话历史
        user_message = st.session_state.api_client.format_message("user", user_input)
        st.session_state.conversation.append(user_message)

        # 获取机器人回复
        with st.chat_message("assistant"):
            with st.spinner("37正在思考..."):
                try:
                    # 模拟打字机效果
                    message_placeholder = st.empty()
                    full_response = ""

                    # 获取完整回复
                    bot_response = st.session_state.api_client.get_response_with_history(
                        st.session_state.conversation
                    )

                    # 逐字显示效果
                    for chunk in bot_response.split():
                        full_response += chunk + " "
                        message_placeholder.markdown(full_response + "▌")
                        time.sleep(0.05)  # 调整速度

                    message_placeholder.markdown(full_response)

                    # 添加到对话历史
                    bot_message = st.session_state.api_client.format_message("assistant", bot_response)
                    st.session_state.conversation.append(bot_message)

                except Exception as e:
                    st.error(f"发生错误: {str(e)}")

        # 增加输入框key以重置输入框
        st.session_state.input_key += 1
        st.rerun()


def add_sidebar_controls():
    """添加侧边栏控制"""
    with st.sidebar:
        st.header("⚙️ 设置")

        # 清空对话按钮
        if st.button("🗑️ 清空对话", use_container_width=True):
            st.session_state.conversation = []
            st.session_state.input_key += 1
            st.rerun()

        # 显示对话统计
        st.markdown("---")
        user_msgs = len([m for m in st.session_state.conversation if m["role"] == "user"])
        bot_msgs = len([m for m in st.session_state.conversation if m["role"] == "assistant"])
        st.metric("对话轮数", f"{user_msgs} : {bot_msgs}")

        # 调试信息（可选）
        if st.checkbox("显示调试信息"):
            st.json(st.session_state.conversation)


def main():
    # 页面配置
    st.set_page_config(
        page_title=APP_CONFIG["title"],
        page_icon="💬",
        layout="wide"
    )

    # 自定义CSS
    st.markdown("""
    <style>
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .stChatInput {
        position: fixed;
        bottom: 10rem;
    }
    </style>
    """, unsafe_allow_html=True)

    # 初始化
    initialize_session_state()
    # 主界面
    st.title(f" {APP_CONFIG['title']}")

    # 显示聊天消息
    display_chat_messages()

    # 处理用户输入
    handle_user_input()

    # 侧边栏控制
    add_sidebar_controls()


if __name__ == "__main__":
    main()