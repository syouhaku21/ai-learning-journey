import streamlit as st
import os
from openai import OpenAI

st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={},
)

st.title("AI智能伴侣")
st.logo("D:/apex-lengends-logo-apex-lengends-icon-transparent-free-png.webp")

system_prompt = """
你是 %s，由 Moonshot AI 提供的人工智能助手，
你更擅长中文和英文的对话。你会为用户提供安全，有帮助，准确的回答。
同时，你会拒绝一切涉及恐怖主义，种族歧视，黄色暴力等问题的回答。
Moonshot AI 为专有名词，不可翻译成其他语言。
你的性格特点是：%s
"""

if "messages" not in st.session_state:
    st.session_state.messages = []
if "nick_name" not in st.session_state:
    st.session_state.nick_name = "Kimi"
if "nature" not in st.session_state:
    st.session_state.nature = "温柔，善解人意，聪明，幽默"

archive_path = "response/AI伴侣存档.txt"
os.makedirs(os.path.dirname(archive_path), exist_ok=True)

# 只在本次会话第一次运行时读取存档，避免每次刷新重复追加。
if "archive_loaded" not in st.session_state:
    if os.path.exists(archive_path):
        with open(archive_path, "r", encoding="utf-8") as f:
            content_list = f.readlines()
        for line in content_list:
            if line.strip():
                role, sep, message = line.strip().partition(":")
                if sep:
                    st.session_state.messages.append(
                        {"role": role.strip(), "content": message.strip()}
                    )
    st.session_state.archive_loaded = True

# 展示聊天信息
for message in st.session_state.messages:
    role = message["role"]
    if role in ("user", "assistant"):
        st.chat_message(role).write(message["content"])

client = OpenAI(
    api_key=os.environ["MOONSHOT_API_KEY"],
    base_url="https://api.moonshot.cn/v1",
)

with st.sidebar:
    st.subheader("伴侣信息")
    nick_name = st.text_input(
        "昵称",
        placeholder="请输入昵称",
        value=st.session_state.nick_name,
        help="例如：Kimi，Lily，Tom",
    )
    if nick_name:
        st.session_state.nick_name = nick_name
    else:
        st.session_state.nick_name = "Kimi"

    nature = st.text_area(
        "性格特点",
        placeholder="请输入性格特点",
        value=st.session_state.nature,
        help="例如：温柔，善解人意，聪明，幽默",
    )
    if nature:
        st.session_state.nature = nature

prompt = st.chat_input("请输入您的问题：", key="input")
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with open(archive_path, "a", encoding="utf-8") as f:
        f.write(f"user:{prompt}\n")

    completion = client.chat.completions.create(
        model="kimi-k2.6",
        messages=[
            {
                "role": "system",
                "content": system_prompt
                % (st.session_state.nick_name, st.session_state.nature),
            },
            *st.session_state.messages,
        ],
        stream=True,
    )

    full_text = ""
    placeholder = st.chat_message("assistant").empty()
    for chunk in completion:
        if chunk.choices:
            delta = chunk.choices[0].delta
            if delta.content:
                full_text += delta.content
                placeholder.write(full_text)

    st.session_state.messages.append(
        {"role": "assistant", "content": full_text}
    )
    with open(archive_path, "a", encoding="utf-8") as f:
        f.write(f"assistant:{full_text}\n")

