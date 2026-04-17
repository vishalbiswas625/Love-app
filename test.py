import streamlit as st
import time
import os

# Page config (FULL WIDTH)
st.set_page_config(page_title="💖 Love App", page_icon="❤️", layout="wide")

# 🔥 FULL SCREEN CSS + ANIMATION
st.markdown("""
<style>
body {
    margin: 0;
    padding: 0;
    overflow: hidden;
}

.stApp {
    background: linear-gradient(-45deg, #ff4b4b, #ff6ec4, #ff9a9e, #fad0c4);
    background-size: 400% 400%;
    animation: gradient 10s ease infinite;
}

@keyframes gradient {
    0% {background-position: 0%}
    50% {background-position: 100%}
    100% {background-position: 0%}
}

.title {
    text-align: center;
    font-size: 70px;
    color: white;
    font-weight: bold;
    margin-top: 100px;
    animation: glow 1s infinite alternate;
}

@keyframes glow {
    from { text-shadow: 0 0 10px #fff; }
    to { text-shadow: 0 0 30px #ff4b4b; }
}

/* Floating Hearts */
.heart {
    position: fixed;
    bottom: -10px;
    color: red;
    animation: float 5s linear infinite;
}

@keyframes float {
    0% { transform: translateY(0); opacity:1; }
    100% { transform: translateY(-100vh); opacity:0; }
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">💖 LOVE EXPERIENCE 💖</div>', unsafe_allow_html=True)

# Input
name = st.text_input("Enter your love's name 💕")

# Button
if st.button("Start 💘"):

    if name.strip() == "":
        st.warning("Enter name first 😅")

    else:
        st.balloons()

        # Typing effect
        text = f"Aashi ❤️ {name}"
        placeholder = st.empty()

        display = ""
        for char in text:
            display += char
            placeholder.markdown(f"<h1 style='text-align:center; color:white;'>{display}</h1>", unsafe_allow_html=True)
            time.sleep(0.05)

        time.sleep(1)

        # Romantic message
        st.markdown(
            f"<h2 style='text-align:center; color:white;'>I love you {name} forever 💖</h2>",
            unsafe_allow_html=True
        )

        # GIF (optional)
        if os.path.exists("aashi_ultra_love.gif"):
            st.image("aashi_ultra_love.gif")

        # 🎵 Background Music
        if os.path.exists("love.mp3"):
            audio_file = open("love.mp3", "rb")
            st.audio(audio_file.read(), format="audio/mp3")

        # Floating hearts (HTML)
        for i in range(20):
            st.markdown(f'<div class="heart" style="left:{i*5}%;">💖</div>', unsafe_allow_html=True)

        # Final Message
        st.success("💍 Will you be mine forever? 💍")

        # Custom message
        msg = st.text_area("Write your love message 💌")
        if msg:
            st.success(f"💖 {msg}")