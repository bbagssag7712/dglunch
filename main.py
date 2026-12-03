import streamlit as st
import base64
import os

st.set_page_config(page_title="당곡고 급식", page_icon="🍚", layout="wide")

st.title("🍚 당곡고 오늘의 급식")

# 눈 내리기 + 스타일
snow = (
    "<style>"
    ".s{position:fixed;top:-20px;color:white;animation:f linear infinite;pointer-events:none;z-index:9999}"
    "@keyframes f{to{transform:translateY(110vh)}}"
    ".stApp{background:#1b2a49}"
    "h1,h2,h3,p,label{color:white!important}"
    ".stButton button{background:white;border:none;border-radius:20px}"
    ".stButton button p{color:#1b2a49!important;font-weight:bold;font-size:20px}"
    ".tree{width:100%;filter:invert(1);mix-blend-mode:screen}"
    "</style>"
)
for i in range(20):
    snow += f"<span class='s' style='left:{i*5}%;animation-duration:{8+i%5}s;animation-delay:{i%4}s'>❄</span>"
st.markdown(snow, unsafe_allow_html=True)

# 오늘의 급식 메뉴: (이름, 그림 주소, 링크)
menus = [
    ("친환경잡곡밥", "https://greatsong.github.io/screens/meal/d/c53d23e437.webp", "https://www.google.com/search?q=친환경잡곡밥"),
    ("꿀호떡", "https://greatsong.github.io/screens/meal/d/59b516dc57.webp", "https://www.google.com/search?q=꿀호떡"),
    ("설렁탕", "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp", "https://www.google.com/search?q=설렁탕"),
    ("고등어무조림", "https://greatsong.github.io/screens/meal/d/99642e7234.webp", "https://www.google.com/search?q=고등어무조림"),
    ("시금치나물", "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp", "https://www.google.com/search?q=시금치나물"),
    ("미트볼데리야끼볶음", "https://greatsong.github.io
