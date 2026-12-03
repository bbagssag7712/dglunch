import streamlit as st
import pandas as pd

st.set_page_config(page_title="당곡고 급식", page_icon="🍚")

# ---------- 눈 내리기 + 배경 ----------
st.markdown("""
<style>
.stApp {
    background-color: #1b2a49;
}

.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label {
    color: white;
}

.snow-layer {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    pointer-events: none;
    z-index: 999999;
    overflow: hidden;
}

.snowflake {
    position: absolute;
    top: -20px;
    color: white;
    font-size: 18px;
    opacity: 0.85;
    animation: snowfall linear infinite;
}

@keyframes snowfall {
    0% {
        transform: translateY(-10vh) translateX(0);
    }
    100% {
        transform: translateY(110vh) translateX(40px);
    }
}
</style>

<div class="snow-layer">
    <span class="snowflake" style="left:3%; animation-duration:8s;">❄</span>
    <span class="snowflake" style="left:10%; animation-duration:12s; animation-delay:2s;">❅</span>
    <span class="snowflake" style="left:18%; animation-duration:9s; animation-delay:1s;">❄</span>
    <span class="snowflake" style="left:25%; animation-duration:14s;">❅</span>
    <span class="snowflake" style="left:33%; animation-duration:10s; animation-delay:3s;">❄</span>
    <span class="snowflake" style="left:42%; animation-duration:11s;">❅</span>
    <span class="snowflake" style="left:50%; animation-duration:8s; animation-delay:2s;">❄</span>
    <span class="snowflake" style="left:58%; animation-duration:13s;">❅</span>
    <span class="snowflake" style="left:66%; animation-duration:9s; animation-delay:1s;">❄</span>
    <span class="snowflake" style="left:74%; animation-duration:12s;">❅</span>
    <span class="snowflake" style="left:82%; animation-duration:10s; animation-delay:3s;">❄</span>
    <span class="snowflake" style="left:90%; animation-duration:14s;">❅</span>
    <span class="snowflake" style="left:97%; animation-duration:9s;">❄</span>
</div>
""", unsafe_allow_html=True)

# ---------- 급식 메뉴 데이터 (직접 수정하세요) ----------
men
