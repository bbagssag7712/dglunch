import streamlit as st

st.set_page_config(page_title="당곡고 급식", page_icon="🍚")

st.title("🍚 당곡고 오늘의 급식")

# 눈 내리기
snow = "<style>.s{position:fixed;top:-20px;color:white;animation:f linear infinite;pointer-events:none;z-index:9999}@keyframes f{to{transform:translateY(110vh)}}.stApp{background:#1b2a49}h1,h2,h3,p,label,span,div[data-testid='stMetricValue'],div[data-testid='stMetricLabel']{color:white!important}</style>"
for i in range(20):
    snow += f"<span class='s' style='left:{i*5}%;animation-duration:{8+i%5}s;animation-delay:{i%4}s'>❄</span>"
st.markdown(snow, unsafe_allow_html=True)

# 급식 메뉴
st.subheader("📋 오늘의 메뉴")
st.write("잡곡밥, 미역국, 돈까스, 김치, 딸기우유")

# 모든 접속자가 함께 쓰는 투표 저장소
@st.cache_resource
def get_votes():
    return {"good": 0, "bad": 0}

votes = get_votes()

# 투표: 버튼 두 개를 나란히
st.subheader("🗳️ 오늘 급식 어때요?")
col1, col2 = st.columns(2)

with col1:
    if st.button("😋 맛있어요", use_container_width=True):
        votes["good"] += 1
with col2:
    if st.button("😭 별로예요", use_container_width=True):
        votes["bad"] += 1

# 결과: 숫자로 크게
r1, r2 = st.columns(2)
r1.metric("😋 맛있어요", f"{votes['good']}표")
r2.metric("😭 별로예요", f"{votes['bad']}표")ㄴ
