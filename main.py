import streamlit as st

st.set_page_config(page_title="당곡고 급식", page_icon="🍚")

st.title("🍚 당곡고 오늘의 급식")

# 눈 내리기
snow = "<style>.s{position:fixed;top:-20px;color:white;animation:f linear infinite;pointer-events:none;z-index:9999}@keyframes f{to{transform:translateY(110vh)}}.stApp{background:#1b2a49}h1,h2,h3,p,label,span,div[data-testid='stMetricValue'],div[data-testid='stMetricLabel']{color:white!important}</style>"
for i in range(20):
    snow += f"<span class='s' style='left:{i*5}%;animation-duration:{8+i%5}s;animation-delay:{i%4}s'>❄</span>"
st.markdown(snow, unsafe_allow_html=True)

# 오늘의 급식 메뉴 (여기를 직접 수정하세요)
menus = ["잡곡밥", "미역국", "돈까스", "김치", "딸기우유"]

# 모든 접속자가 함께 쓰는 투표 저장소 (메뉴마다 좋아요/싫어요)
@st.cache_resource
def get_votes():
    return {m: {"good": 0, "bad": 0} for m in menus}

votes = get_votes()

st.subheader("🗳️ 메뉴별로 투표해주세요")

for m in menus:
    c1, c2, c3 = st.columns([2, 1, 1])
    c1.markdown(f"### {m}")
    if c2.button(f"👍 {votes[m]['good']}", key=f"good_{m}", use_container_width=True):
        votes[m]["good"] += 1
        st.rerun()
    if c3.button(f"👎 {votes[m]['bad']}", key=f"bad_{m}", use_container_width=True):
        votes[m]["bad"] += 1
        st.rerun()
