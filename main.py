import streamlit as st

st.set_page_config(page_title="당곡고 급식", page_icon="🍚")

st.title("🍚 당곡고 오늘의 급식")

# 눈 내리기
snow = "<style>.s{position:fixed;top:-20px;color:white;animation:f linear infinite;pointer-events:none;z-index:9999}@keyframes f{to{transform:translateY(110vh)}}.stApp{background:#1b2a49}h1,h2,h3,p,label,span,div[data-testid='stMetricValue'],div[data-testid='stMetricLabel']{color:white!important}</style>"
for i in range(20):
    snow += f"<span class='s' style='left:{i*5}%;animation-duration:{8+i%5}s;animation-delay:{i%4}s'>❄</span>"
st.markdown(snow, unsafe_allow_html=True)

# 오늘의 급식 메뉴: (이름, 그림 주소, 링크)  <- 여기를 직접 수정하세요
menus = [
    ("친환경잡곡밥", "https://greatsong.github.io/screens/meal/d/c53d23e437.webp", "https://www.google.com/search?q=친환경잡곡밥"),
    ("꿀호떡", "https://greatsong.github.io/screens/meal/d/59b516dc57.webp", "https://www.google.com/search?q=꿀호떡"),
    ("설렁탕", "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp", "https://www.google.com/search?q=설렁탕"),
    ("고등어무조림", "https://greatsong.github.io/screens/meal/d/99642e7234.webp", "https://www.google.com/search?q=고등어무조림"),
    ("시금치나물", "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp", "https://www.google.com/search?q=시금치나물"),
    ("미트볼데리야끼볶음", "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp", "https://www.google.com/search?q=미트볼데리야끼볶음"),
    ("배추김치", "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp", "https://www.google.com/search?q=배추김치"),
]

# 모든 접속자가 함께 쓰는 투표 저장소 (메뉴 이름마다 좋아요/싫어요)
@st.cache_resource
def get_votes():
    return {name: {"good": 0, "bad": 0} for name, img, link in menus}

votes = get_votes()

st.subheader("🗳️ 메뉴별로 투표해주세요")

for name, img, link in menus:
    c0, c1, c2, c3 = st.columns([1, 2, 1, 1])
    # 왼쪽: 메뉴 그림 (누르면 링크 열림)
    c0.markdown(
        f"<a href='{link}' target='_blank'><img src='{img}' width='80' style='border-radius:10px'></a>",
        unsafe_allow_html=True,
    )
    # 가운데: 메뉴 이름
    c1.markdown(f"### {name}")
    # 오른쪽: 투표 버튼
    if c2.button(f"👍 {votes[name]['good']}", key=f"good_{name}", use_container_width=True):
        votes[name]["good"] += 1
        st.rerun()
    if c3.button(f"👎 {votes[name]['bad']}", key=f"bad_{name}", use_container_width=True):
        votes[name]["bad"] += 1
        st.rerun()
