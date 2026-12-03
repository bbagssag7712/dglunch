import streamlit as st

st.set_page_config(page_title="당곡고 급식", page_icon="🍚")

st.title("🍚 당곡고 오늘의 급식")

# 눈 내리기
snow = "<style>.s{position:fixed;top:-20px;color:white;animation:f linear infinite;pointer-events:none;z-index:9999}@keyframes f{to{transform:translateY(110vh)}}.stApp{background:#1b2a49}h1,h2,h3,p,label,span,div[data-testid='stMetricValue'],div[data-testid='stMetricLabel']{color:white!important}</style>"
for i in range(20):
    snow += f"<span class='s' style='left:{i*5}%;animation-duration:{8+i%5}s;animation-delay:{i%4}s'>❄</span>"
st.markdown(snow, unsafe_allow_html=True)

# 오늘의 급식 메뉴: (이름, 이모지, 링크)  <- 여기를 직접 수정하세요
menus = [
    ("잡곡밥", "🍚", "https://www.google.com/search?q=잡곡밥"),
    ("미역국", "🍲", "https://www.google.com/search?q=미역국"),
    ("돈까스", "🍖", "https://www.google.com/search?q=돈까스"),
    ("김치", "🥬", "https://www.google.com/search?q=김치"),
    ("딸기우유", "🍓", "https://www.google.com/search?q=딸기우유"),
]

# 모든 접속자가 함께 쓰는 투표 저장소 (메뉴 이름마다 좋아요/싫어요)
@st.cache_resource
def get_votes():
    return {name: {"good": 0, "bad": 0} for name, emoji, link in menus}

votes = get_votes()

st.subheader("🗳️ 메뉴별로 투표해주세요")

for name, emoji, link in menus:
    c1, c2, c3 = st.columns([2, 1, 1])
    # 이름 없이 이모지만 보이고, 누르면 링크로 이동
    c1.markdown(
        f"<a href='{link}' target='_blank' style='font-size:48px;text-decoration:none'>{emoji}</a>",
        unsafe_allow_html=True,
    )
    if c2.button(f"👍 {votes[name]['good']}", key=f"good_{name}", use_container_width=True):
        votes[name]["good"] += 1
        st.rerun()
    if c3.button(f"👎 {votes[name]['bad']}", key=f"bad_{name}", use_container_width=True):
        votes[name]["bad"] += 1
        st.rerun()
