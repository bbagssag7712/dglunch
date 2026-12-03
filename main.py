import streamlit as st
import base64
import os

st.set_page_config(page_title="당곡고 급식", page_icon="🍚", layout="wide")
st.title("🍚 당곡고 오늘의 급식")

# 눈 내리기 + 스타일
css = (
    "<style>"
    ".s{position:fixed;top:-20px;color:white;"
    "animation:f linear infinite;pointer-events:none;z-index:9999}"
    "@keyframes f{to{transform:translateY(110vh)}}"
    ".stApp{background:#1b2a49}"
    "h1,h2,h3,p,label{color:white!important}"
    ".stButton button{background:white;border:none;border-radius:20px}"
    ".stButton button p{color:#1b2a49!important;"
    "font-weight:bold;font-size:20px}"
    ".treebox{background:white;border-radius:20px;padding:10px}"
    ".treebox img{width:100%;display:block}"
    "</style>"
)
for i in range(20):
    css += (
        f"<span class='s' style='left:{i*5}%;"
        f"animation-duration:{8+i%5}s;"
        f"animation-delay:{i%4}s'>❄</span>"
    )
st.markdown(css, unsafe_allow_html=True)

# 그림 주소의 공통 앞부분
BASE = "https://greatsong.github.io/screens/meal/d/"

# 오늘의 급식 메뉴: (이름, 그림 파일명)
menus = [
    ("친환경잡곡밥", "c53d23e437.webp"),
    ("꿀호떡", "59b516dc57.webp"),
    ("설렁탕", "5e8289afa5.webp"),
    ("고등어무조림", "99642e7234.webp"),
    ("시금치나물", "84e0a53dd7.webp"),
    ("미트볼데리야끼볶음", "9a1ecd6e01.webp"),
    ("배추김치", "5c64fa15e3.webp"),
]


# 모든 접속자가 함께 쓰는 투표 저장소
@st.cache_resource
def get_votes():
    return {name: {"good": 0, "bad": 0} for name, f in menus}


votes = get_votes()


# 트리 이미지를 찾아서 화면에 넣을 수 있는 형태로 바꾸기
def tree_html():
    here = os.path.dirname(os.path.abspath(__file__))
    types = {"png": "png", "jpg": "jpeg", "jpeg": "jpeg", "webp": "webp"}
    for ext, mime in types.items():
        path = os.path.join(here, "tree." + ext)
        if os.path.exists(path):
            with open(path, "rb") as f:
                data = base64.b64encode(f.read()).decode()
            return (
                "<div class='treebox'>"
                f"<img src='data:image/{mime};base64,{data}'>"
                "</div>"
            )
    files = ", ".join(os.listdir(here))
    return f"<p>tree 파일을 못 찾았어요. 현재 폴더 파일: {files}</p>"


left, right = st.columns([3, 2])

with left:
    st.subheader("🗳️ 메뉴별로 투표해주세요")
    for name, file in menus:
        img = BASE + file
        link = "https://www.google.com/search?q=" + name
        c0, c1, c2, c3 = st.columns([1, 2, 1, 1])
        c0.markdown(
            f"<a href='{link}' target='_blank'>"
            f"<img src='{img}' width='80'></a>",
            unsafe_allow_html=True,
        )
        c1.markdown(f"### {name}")
        good = votes[name]["good"]
        bad = votes[name]["bad"]
        if c2.button(f"👍 {good}", key=f"good_{name}"):
            votes[name]["good"] += 1
            st.rerun()
        if c3.button(f"👎 {bad}", key=f"bad_{name}"):
            votes[name]["bad"] += 1
            st.rerun()

with right:
    st.markdown(tree_html(), unsafe_allow_html=True)
