import streamlit as st
import base64

# ----------------------
# 初始化页面状态
# ----------------------
if "page" not in st.session_state:
    st.session_state.page = 1
if "name" not in st.session_state:
    st.session_state.name = ""

# ----------------------
# 背景音乐函数（第2页及以后自动播放）
# ----------------------
def add_bg_music(music_file="suyan.mp3"):
    try:
        with open(music_file, "rb") as f:
            audio_bytes = f.read()
        audio_base64 = base64.b64encode(audio_bytes).decode()
        audio_html = f"""
        <audio autoplay loop hidden>
            <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
        
        """
        st.markdown(audio_html, unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("⚠️ 未找到背景音乐文件 suyan.mp3")

# ----------------------
# 第1页：姓名验证页（配1.jpg）
# ----------------------
if st.session_state.page == 1:
    st.title("🎈 超级聪明蛋制作")
    st.image("1.jpg", use_column_width=True)
    st.subheader("第1页：请输入你的名字")
    name = st.text_input("你的名字：")
    
    if st.button("进入下一页"):
        if name.strip() in ["陈俪丹", "豆浆"]:
            st.session_state.name = name
            st.session_state.page = 2
        else:
            st.error("❌ 只有陈俪丹或豆浆才能进入哦！")

# ----------------------
# 第2页：欢迎页（配2.jpg + 背景音乐）
# ----------------------
elif st.session_state.page == 2:
    add_bg_music()
    st.title(f"你好，{st.session_state.name}！🎉")
    st.image("2.jpg", use_column_width=True)
    st.subheader("第2页：我简直是天才")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("返回上一页"):
            st.session_state.page = 1
    with col2:
        if st.button("前往第3页"):
            st.session_state.page = 3

# ----------------------
# 第3页（配3.jpg）
# ----------------------
elif st.session_state.page == 3:
    add_bg_music()
    st.title(f"{st.session_state.name}，你这些照片拍的不孬")
    st.image("3.jpg", use_column_width=True)
    st.subheader("12345")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("返回上一页"):
            st.session_state.page = 2
    with col2:
        if st.button("前往第4页"):
            st.session_state.page = 4

# ----------------------
# 第4页（配4.jpg）
# ----------------------
elif st.session_state.page == 4:
    add_bg_music()
    st.title(f"{st.session_state.name}，第4页🌟")
    st.image("4.jpg", use_column_width=True)
    st.subheader("还有1页")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("返回上一页"):
            st.session_state.page = 3
    with col2:
        if st.button("前往第5页"):
            st.session_state.page = 5

# ----------------------
# 第5页（配5.jpg）
# ----------------------
elif st.session_state.page == 5:
    add_bg_music()
    st.title(f"{st.session_state.name}，第5页💫")
    st.image("5.jpg", use_column_width=True)
    st.subheader("不对，现在还有一页")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("返回上一页"):
            st.session_state.page = 4
    with col2:
        if st.button("前往最终页"):
            st.session_state.page = 6

# ----------------------
# 第6页：最终页（配6.jpg）
# ----------------------
elif st.session_state.page == 6:
    add_bg_music()
    st.title(f"🎉 恭喜{st.session_state.name}还有不到3个月结束实习")
    st.image("6.jpg", use_column_width=True)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("返回第5页"):
            st.session_state.page = 5
    with col2:
        if st.button("回到首页"):
            st.session_state.page = 1