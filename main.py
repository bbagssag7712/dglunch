
import streamlit as st
import streamlit.components.v1 as components

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎄",
    layout="centered"
)

# 크리스마스 배경과 눈 내리는 효과
components.html("""
<div id="christmas">
    <div class="lights">🔴 🟡 🟢 🔴 🟡 🟢 🔴</div>
    <div class="tree">🎄</div>
    <div class="greeting">MERRY CHRISTMAS</div>
    <div class="subtitle">❄️ 따뜻한 겨울, 맛있는 급식 ❄️</div>
    <div id="snow"></div>
</div>

<style>
#christmas {
    position: relative;
    height: 300px;
    width: 100%;
    overflow: hidden;
    border-radius: 20px;
    background: linear-gradient(
        180deg, #071b35, #123d52, #28647a
    );
    text-align: center;
    color: white;
}

.lights {
    padding-top: 15px;
    font-size: 22px;
    animation: blink 1s infinite alternate;
}

.tree {
    font-size: 75px;
    margin-top: 5px;
}

.greeting {
    font-size: 27px;
    font-weight: bold;
    letter-spacing: 3px;
    color: #ffdf8a;
    text-shadow: 0 0 15px #ffb347;
}

.subtitle {
    font-size: 14px;
    margin-top: 8px;
}

.snowflake {
    position: absolute;
    top: -20px;
    color: white;
    pointer-events: none;
    animation: fall linear infinite;
}

@keyframes fall {
    0% {
        transform: translateY(-20px) rotate(0deg);
        opacity: 1;
    }
    100% {
        transform: translateY(330px) rotate(360deg);
        opacity: 0.2;
    }
}

@keyframes blink {
    from { opacity: 0.6; }
    to { opacity: 1; }
}
</style>

<script>
const snow = document.getElementById("snow");

for (let i = 0; i < 45; i++) {
    const flake = document.createElement("div");
    flake.className = "snowflake";
    flake.innerHTML = "❄";
    flake.style.left = Math.random() * 100 + "%";
    flake.style.fontSize = (Math.random() * 15 + 10) + "px";
    flake.style.animationDuration = (Math.random() * 5 + 4) + "s";
    flake.style.animationDelay = Math.random() * 5 + "s";
    snow.appendChild(flake);
}
</script>
""", height=320)

# 앱 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 오늘의 점심 메뉴")
st.write("오늘의 급식은 어떠신가요? 👍 또는 👎를 눌러 주세요!")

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

# 투표 데이터 초기화
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"like": 0, "dislike": 0}
        for menu in menus
    }

# 인기 메뉴 점수 계산
scores = {
    menu: votes["like"] - votes["dislike"]
    for menu, votes in st.session_state.votes.items()
}

max_score = max(scores.values())

# 인기 메뉴 표시
st.divider()
st.subheader("🏆 오늘의 인기 메뉴")

if all(
    v["like"] == 0 and v["dislike"] == 0
    for v in st.session_state.votes.values()
):
    st.write("아직 투표한 메뉴가 없어요!")
else:
    for menu, score in scores.items():
        if score == max_score:
            st.success(f"🏅 {menu} ({score}점)")

# 전체 투표 수 계산
total_like = sum(
    v["like"] for v in st.session_state.votes.values()
)

total_dislike = sum(
    v["dislike"] for v in st.session_state.votes.values()
)

col1, col2 = st.columns(2)

with col1:
    st.metric("👍 전체 따봉", total_like)

with col2:
    st.metric("👎 전체 역따봉", total_dislike)

# 급식 메뉴 표시
st.divider()
st.subheader("🍽️ 오늘의 급식")

for i, (menu, image_url) in enumerate(menus.items()):

    # 메뉴별 사진, 이름, 투표 버튼
    col1, col2, col3, col4 = st.columns([1, 3, 1, 1])

    with col1:
        st.image(image_url, width=75)

    with col2:
        st.write("")
        st.write(f"**{menu}**")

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

    st.divider()

# 마지막 인사
st.markdown(
    "<h3 style='text-align:center;'>🎄 맛있는 점심 먹고 행복한 하루 보내세요! 🎅</h3>",
    unsafe_allow_html=True
)
