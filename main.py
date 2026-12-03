
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎄",
    layout="wide"
)

# 크리스마스 전체 배경 디자인
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071b29, #103b3b, #092b35);
    color: white;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

h1, h2, h3, p, label {
    color: white !important;
}

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.10);
    padding: 15px;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.2);
}

div[data-testid="stButton"] button {
    border-radius: 12px;
    font-weight: bold;
    border: 1px solid rgba(255,255,255,0.3);
    background: #174b48;
    color: white;
}

div[data-testid="stButton"] button:hover {
    background: #23745d;
    border-color: #f5d88b;
    color: white;
}

.menu-card {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 16px;
    padding: 12px;
    margin-bottom: 8px;
}

hr {
    border-color: rgba(255,255,255,0.2);
}
</style>
""", unsafe_allow_html=True)

# 화면 전체에 눈 내리기
components.html("""
<div id="snow-area"></div>

<style>
#snow-area {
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
    opacity: 0.85;
    animation: snowfall linear infinite;
}

@keyframes snowfall {
    0% {
        transform: translateY(-20px) translateX(0);
        opacity: 0;
    }
    10% { opacity: 0.9; }
    100% {
        transform: translateY(105vh) translateX(40px);
        opacity: 0.2;
    }
}

</style>

<script>
const area = document.getElementById("snow-area");

for (let i = 0; i < 90; i++) {
    const snow = document.createElement("div");
    snow.className = "snowflake";
    snow.innerHTML = "❄";
    snow.style.left = Math.random() * 100 + "vw";
    snow.style.fontSize = (Math.random() * 12 + 8) + "px";
    snow.style.animationDuration = (Math.random() * 8 + 5) + "s";
    snow.style.animationDelay = (Math.random() * 8) + "s";
    area.appendChild(snow);
}
</script>
""", height=0)

# 상단 크리스마스 장식
st.markdown("""
<div style="
    text-align:center;
    background:linear-gradient(120deg,#174b42,#092c35);
    padding:25px;
    border-radius:20px;
    border:2px solid #d6b96d;
    margin-bottom:20px;
">
    <div style="font-size:35px;">🎄 ✨ 🎅 ✨ 🎄</div>
    <h1 style="color:#ffe5a0 !important; font-size:38px;">
        두근두근 급식실
    </h1>
    <h3 style="color:white !important;">
        ❄️ 12월 3일 (목) 오늘의 점심 ❄️
    </h3>
    <p style="color:#d9e9e6 !important;">
        오늘 가장 맛있는 급식 메뉴는 무엇일까요?
    </p>
</div>
""", unsafe_allow_html=True)

# 메뉴와 사진 주소
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# 투표 데이터 저장
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"like": 0, "dislike": 0}
        for menu in menus
    }

# 인기 메뉴 계산
scores = {
    menu: votes["like"] - votes["dislike"]
    for menu, votes in st.session_state.votes.items()
}

max_score = max(scores.values())

# 전체 투표 수 계산
total_like = sum(
    v["like"] for v in st.session_state.votes.values()
)

total_dislike = sum(
    v["dislike"] for v in st.session_state.votes.values()
)

# 인기 메뉴
st.markdown("## 🏆 오늘의 인기 메뉴")

if total_like + total_dislike == 0:
    st.info("아직 투표가 없어요! 첫 번째 투표자가 되어 보세요.")
else:
    for menu, score in scores.items():
        if score == max_score:
            st.success(f"🎖️ {menu}  |  {score}점")

# 투표 현황
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("👍 전체 따봉", total_like)

with col2:
    st.metric("👎 전체 역따봉", total_dislike)

with col3:
    st.metric("🗳️ 전체 투표", total_like + total_dislike)

st.divider()

# 점심 메뉴
st.markdown("## 🍽️ 오늘의 점심 메뉴")
st.caption("마음에 드는 메뉴에 따봉을 눌러 주세요!")

# 메뉴별 사진과 투표 버튼
for i, (menu, image_url) in enumerate(menus.items()):

    st.markdown('<div class="menu-card">', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns([1.2, 3.5, 1.3, 1.3])

    with col1:
        st.image(image_url, width=85)

    with col2:
        st.write("")
        st.markdown(f"**{menu}**")
        st.caption(
            f"현재 점수: {scores[menu]}점"
        )

    with col3:
        if st.button(
            f"👍 {st.session_state.votes[menu]['like']}",
            key=f"like_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["like"] += 1
            st.rerun()

    with col4:
        if st.button(
            f"👎 {st.session_state.votes[menu]['dislike']}",
            key=f"dislike_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["dislike"] += 1
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# 하단 장식
st.markdown("""
<div style="
    text-align:center;
    padding:25px;
    color:#ffe5a0;
">
    <h2>🎄 Merry Christmas 🎄</h2>
    <p>따뜻하고 맛있는 하루 보내세요! ☃️</p>
</div>
""", unsafe_allow_html=True)
