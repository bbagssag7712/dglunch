import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="당곡고 급식", page_icon="🍚")

# ---------- 눈송이 자동 생성 ----------
flakes = ""
for i in range(30):
    left = random.randint(0, 98)
    duration = random.randint(8, 15)
    delay = random.randint(0, 5)
    symbol = random.choice(["❄", "❅"])
    flakes += (
        '<span class="snowflake" style="left:' + str(left) + '%; '
        'animation-duration:' + str(duration) + 's; '
        'animation-delay:' + str(delay) + 's;">' + symbol + '</span>'
    )

# ---------- CSS (따옴표 3개 없이 한 줄씩 이어붙이기) ----------
css = (
    '<style>'
    '.stApp { background-color: #1b2a49; }'
    '.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label { color: white; }'
    '.snow-layer { position: fixed; top: 0; left: 0; width: 100vw; height: 100vh;'
    ' pointer-events: none; z-index: 999999; overflow: hidden; }'
    '.snowflake { position: absolute; top: -20px; color: white; font-size: 18px;'
    ' opacity: 0.85; animation: snowfall linear infinite; }'
    '@keyframes snowfall {'
    ' 0% { transform: translateY(-10vh) translateX(0); }'
    ' 100% { transform: translateY(110vh) translateX(40px); }'
    '}'
    '</style>'
)

st.markdown(css, unsafe_allow_html=True)
st.markdown('<div class="snow-layer">' + flakes + '</div>', unsafe_allow_html=True)

# ---------- 급식 메뉴 데이터 (직접 수정하세요) ----------
menu = {
    "밥": "잡곡밥",
    "국": "미역국",
    "메인 반찬": "돈까스",
    "반찬 1": "김치",
    "반찬 2": "콩나물무침",
    "후식": "딸기우유",
}

# ---------- 모든 접속자가 함께 쓰는 투표 저장소 ----------
@st.cache_resource
def get_votes():
    return {"😋 맛있어요": 0, "😐 보통이에요": 0, "😭 별로예요": 0}

votes = get_votes()

# ---------- 화면 ----------
st.title("🍚 당곡고 오늘의 급식")

st.subheader("📋 오늘의 메뉴")
for category, food in menu.items():
    st.write(f"**{category}** : {food}")

st.divider()

st.subheader("🗳️ 오늘 급식 어때요?")
choice = st.radio("투표해주세요", list(votes.keys()))

if st.button("투표하기"):
    votes[choice] += 1
    st.success(f"'{choice}'에 투표했어요!")

st.subheader("📊 투표 결과")
df = pd.DataFrame({"투표 수": votes})
st.bar_chart(df)
st.write(f"총 투표 수: {sum(votes.values())}표")
