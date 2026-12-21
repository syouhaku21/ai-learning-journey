import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🧊",
    #布局
    layout="wide",
    #控制侧边栏状态
    initial_sidebar_state="expanded",
    menu_items={}
)

#生成会话标识函数
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

#保存对话信息的函数
SESSION_DIR = "response/sessions"

def save_session():
    """保存当前会话信息到 reponse/sessions/{id}.json"""
    if not st.session_state.current_session:
                return
    os.makedirs(SESSION_DIR, exist_ok=True)
                #构建新的对话对象
    session_data = {
        "session_id": st.session_state.current_session,
        "messages": st.session_state.messages,
        "nick_name": st.session_state.nick_name,
        "nature": st.session_state.nature,
    }
     #保存会话数据     
    path = os.path.join(SESSION_DIR, f"{st.session_state.current_session}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=4)                
                
    #             #如果session_data不存在，则创建一个空的列表
    # if not os.path.exists("response/sessions.json"):
    #                 os.makedirs("response/sessionns",exist_ok=True)

          
                
#加载所有的会话列表信息
def load_sessions():
    """从 response/sessions 读取全部会话列表（按时间倒序）"""
    sessions = []
    if not os.path.exists(SESSION_DIR):
        return sessions
    for file in os.listdir(SESSION_DIR):
        if file.endswith(".json"):
            try:
                with open(os.path.join(SESSION_DIR, file), "r", encoding="utf-8") as f:
                    sessions.append(json.load(f))
            except (json.JSONDecodeError, OSError) as e:
                st.warning(f"跳过损坏的会话文件 {file}: {e}")
    return sorted(sessions, key=lambda x: x["session_id"], reverse=True)


#加载指定的会话列表信息
def load_session(session_id):
    try:
        if os.path.exists(f"response/sessions.json/{session_id}.json"):
            with open(f"response/sessions.json/{session_id}.json","r",encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.messages = session_data["messages"]
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.nature = session_data["nature"]
                return session_data
    except Exception as e:
        st.error(f"加载会话 {session_id} 失败: {e}")
        return None
    
#删除会话信息函数
def delete_session(session_id):
    try:
        if os.path.exists(f"response/sessions.json/{session_id}.json"):
            os.remove(f"response/sessions.json/{session_id}.json")#删除指定的会话文件
            #如果删除的是当前会话，则清空当前会话信息
            if st.session_state.current_session == session_id:
                st.session_state.messages = []
                st.session_state.nick_name = "Kimi"
                st.session_state.nature = "温柔，善解人意，聪明，幽默"
                st.session_state.current_session = generate_session_name()
            st.success(f"会话 {session_id} 删除成功！")
            return True
        else:
            st.warning(f"会话 {session_id} 不存在！")
            return False
    except Exception as e:
        st.error(f"删除会话 {session_id} 失败: {e}")
        return False        






#大标题
st.title("AI智能伴侣")
#logo
st.logo("assets/logo.png")   # 相对路径，仓库内有这个文件
# st.logo("D:/apex-lengends-logo-apex-lengends-icon-transparent-free-png.webp")
#系统提示词
system_prompt = """
你是 %s，由 Moonshot AI 提供的人工智能助手，
你更擅长中文和英文的对话。你会为用户提供安全，有帮助，准确的回答。
同时，你会拒绝一切涉及恐怖主义，种族歧视，黄色暴力等问题的回答。
Moonshot AI 为专有名词，不可翻译成其他语言。
你的性格特点是：%s

"""
#初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []
#昵称
if "nick_name" not in st.session_state:
    st.session_state.nick_name = "Kimi"
#性格
if "nature" not in st.session_state:
    st.session_state.nature = "温柔，善解人意，聪明，幽默"
#会话标识
if"current_session" not in st.session_state:
    #%Y-%m-%d_%H-%M-%S %Y- 年%m- 月%d -日_%H- 小时%M- 分钟%S- 秒钟
    st.session_state.current_session = generate_session_name()

#展示聊天信息
st.text(f"会话名称：{st.session_state.current_session}")
for message in st.session_state.messages:#{"role": "user", "content": prompt}
    st.chat_message(message["role"]).write(message["content"])
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    else:    
        st.chat_message("assistant").write(message["content"])


api_key = os.environ.get("MOONSHOT_API_KEY")
if not api_key:
    st.error("未检测到 MOONSHOT_API_KEY 环境变量。请先执行：setx MOONSHOT_API_KEY \"你的key\"（Windows）或 export MOONSHOT_API_KEY=你的key（Mac/Linux），然后重启终端。")
    st.stop()   # 直接停止渲染后续内容

client = OpenAI(api_key=api_key, base_url="https://api.moonshot.cn/v1")
# 模型调用处：网络/接口失败不让应用崩
if prompt:
    ...
    try:
        completion = client.chat.completions.create(...)
        full_text = ""
        for chunk in completion:
            delta = chunk.choices[0].delta
            if delta.content:
                full_text += delta.content
        st.chat_message("assistant").write(full_text)
        st.session_state.messages.append({"role": "assistant", "content": full_text})
        save_session()          # 顺便解决"关页不落盘"的缺口
    except Exception as e:
        st.error(f"模型调用失败：{e}")   # 弹给用户看，程序继续活着
        st.session_state.messages.pop()   # 把刚 append 的 user 消息撤回，避免脏数据    
# #创建AI大模型交互客户端对象
# client = OpenAI(
#     api_key=os.environ["MOONSHOT_API_KEY"],
#     base_url = "https://api.moonshot.cn/v1",
# )
#左侧侧边栏
# st.sidebar.subheader("伴侣信息")
# nick_name = st.sidebar.text_input("昵称")
with st.sidebar:

    #会话信息
    st.subheader("AI控制面板")
    #新建会话
    if st.button("新建会话",width="stretch",icon="c:\Users\蒋博\AppData\Local\Temp\SGPicFaceTpBq\16340\008DD89F.jpg"):
        #1.保存当前对话信息
        save_session()    
        #2.创建新的会话
        if st.session_state.messages:
            st.session_state.messages = []
            st.session_state.current_session = generate_session_name()
            save_session()
            st.rerun()#重新运行该脚本，刷新页面

#会话历史
st.text("会话历史")
sessions = load_sessions()
for session in sessions:
    col1,col2 = st.columns([4,1])
    with col1:
        if st.button(session["session_id"],width="stretch",icon="☺"):
            #1.保存当前对话信息
            save_session()
            #2.加载选中的会话信息
            st.session_state.messages = session["messages"]
            st.session_state.nick_name = session["nick_name"]
            st.session_state.nature = session["nature"]
            st.session_state.current_session = session["session_id"]
            st.rerun()#重新运行该脚本，刷新页面
    with col2:
        if st.button("删除",key=f"del_{session['session_id']}"):
            #删除选中的会话信息
            delete_session(session["session_id"])
            st.rerun()#重新运行该脚本，刷新页面

# st.button(session,width="stretch",icon="☺")
# st.button("删除",width="stretch",icon="☺")


#分割线
st.divider()


#伴侣信息
st.subheader("伴侣信息")
nick_name = st.text_input("昵称",placeholder="请输入昵称",value=st.session_state.nick_name,help="例如：Kimi，Lily，Tom")
if nick_name:
    st.session_state.nick_name = nick_name
else:
    st.session_state.nick_name = "Kimi"
nature  = st.text_area(
    "性格特点",
    placeholder="请输入性格特点",
    value=st.session_state.nature,
    help="例如：温柔，善解人意，聪明，幽默"
    )
if nature:
    st.session_state.nature = nature    
#输入框
prompt = st.chat_input("请输入您的问题：", key="input")
if prompt:
    st.chat_message("user").write(prompt)
    print("---------------> 调用AI大模型，提示词:",prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})


#调用ai大模型
# print([
#         {"role": "system", "content": system_prompt},
#         *st.session_state.messages
# ])
    completion = client.chat.completions.create(
        model="kimi-k2.6",
        messages = [
                {"role": "system", "content": system_prompt % (st.session_state.nick_name,st.session_state.nature)},
                *st.session_state.messages
            ],
        stream=True,
    )
    full_text = ""
    for chunk in completion:
        delta = chunk.choices[0].delta
        if delta.content:
            full_text += delta.content
    st.chat_message("assistant").write(full_text)

    st.session_state.messages.append({"role": "assistant", "content": full_text})
            # completion = client.chat.completions.create(
            #     model = "kimi-k2.6",
            #     messages = [
            #         {"role": "system", "content": system_prompt},
            #         *st.session_state.messages
            #     ],
            #     stream = False,
            # )


            
            # #非流式输出的解析方式
            # # print("<-----------大模型返回的结果：",completion.choices[0].message.content)
            # # st.chat_message("assistant").write(completion.choices[0].message.content)
            # #流式输出的解析方式
            # completion_messages = st.empty()#创建一个空的组件，用与展示大模型的返回结果

            # for chunk in completion:
            #     if chunk.choices[0].delta.get("content"):
            #         st.chat_message("assistant").write(chunk.choices[0].delta.content, end="")
            #保存大模型返回的结果
    

#读取写入文件
# with open("response/AI伴侣存档.txt","r",encoding="utf-8") as f:

#读取文件内容
# content = f.read() #读取所有内容
# print(content)
#     content_list = f.readlines("\n") #按行分割
# for line in content_list:
#     if line.strip(): #去掉空行
#         role, message = line.split(":", 1) #按第一个冒号分割
#         st.session_state.messages.append({"role": role.strip(), "content": message.strip()})
# #关闭文件
# f.close()


user = {
    "name": "Kimi",
    "age": 18,
    "gender": "female",
    "hobbies": ["reading", "traveling", "cooking"],
}
with open("response/user.json","w",encoding="utf-8") as f:
    #ensure_ascii=False默认为True，表示不使用ASCII编码，indent=4表示缩进4个空格
    #indent:会在输出的JSON数据中添加缩进，使其更易读。缩进的空格数由indent参数指定，通常为2或4个空格。

    json.dump(user, f, ensure_ascii=False, indent=4)


with open("response/user.json","r",encoding="utf-8") as f:
    user = json.load(f)
    print(user)
    print(type(user))    


with open("response/user.json","r",encoding="utf-8") as f:
    content = f.read()
    print(content)

with open("response/user.json","a",encoding="utf-8") as f:
    content_list = f.readlines()
    for line in content_list:
        if line.strip():
            key, value = line.split(":", 1)
            print(f"{key.strip()}: {value.strip()}")    