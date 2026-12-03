import streamlit as st

st.set_page_config(page_title="당곡고 급식", page_icon="🍚", layout="wide")

st.title("🍚 당곡고 오늘의 급식")

# 눈 내리기 + 스타일
snow = (
    "<style>"
    ".s{position:fixed;top:-20px;color:white;animation:f linear infinite;pointer-events:none;z-index:9999}"
    "@keyframes f{to{transform:translateY(110vh)}}"
    "@keyframes tw{0%,100%{opacity:1}50%{opacity:0.3}}"
    ".stApp{background:#1b2a49}"
    "h1,h2,h3,p,label{color:white!important}"
    ".stButton button{background:white;color:#1b2a49!important;font-weight:bold;font-size:22px}"
    ".stButton button p{color:#1b2a49!important}"
    ".cnt{color:#ffd54f;font-size:28px;font-weight:bold;text-align:center}"
    ".tree{text-align:center;line-height:1.3;font-size:34px}"
    ".star{animation:tw 1s infinite}"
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
    ("미트볼데리야끼볶음", "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp", "https://www.google.com/search?q=미트볼데리야끼볶음"),
    ("배추김치", "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp", "https://www.google.com/search?q=배추김치"),
]

# 모든 접속자가 함께 쓰는 투표 저장소
@st.cache_resource
def get_votes():
    return {name: {"good": 0, "bad": 0} for name, img, link in menus}

votes = get_votes()

# 화면을 왼쪽(메뉴) / 오른쪽(트리)로 나누기
left, right = st.columns([3, 1])

with left:
    st.subheader("🗳️ 메뉴별로 투표해주세요")
    for name, img, link in menus:
        c0, c1, c2, c3 = st.columns([1, 2, 1, 1])
        c0.markdown(
            f"<a href='{link}' target='_blank'><img src='{img}' width='80' style='border-radius:10px'></a>",
            unsafe_allow_html=True,
        )
        c1.markdown(f"### {name}")
        if c2.button("👍", key=f"good_{name}", use_container_width=True):
            votes[name]["good"] += 1
            st.rerun()
        c2.markdown(f"<div class='cnt'>{votes[name]['good']}</div>", unsafe_allow_html=True)
        if c3.button("👎", key=f"bad_{name}", use_container_width=True):
            votes[name]["bad"] += 1
            st.rerun()
        c3.markdown(f"<div class='cnt'>{votes[name]['bad']}</div>", unsafe_allow_html=True)

with right:
    st.markdown(
        "<div class='tree'>"
        "<div class='star'>⭐</div>"
        "<div>🎄</div>"
        "<div>🎄🎄</div>"
        "<div>🎄🎁🎄</div>"
        "<div>🎄🎄🎄🎄</div>"
        "<div>🎄🔔🎄🎁🎄</div>"
        "<div>🎄🎄🎄🎄🎄🎄</div>"
        "<div>🟫</div>"
        "<div>🎁🎅🎁</div>"
        "</div>",
        unsafe_allow_html=True,
    )
