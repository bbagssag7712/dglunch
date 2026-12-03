
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍚",
    layout="centered"
)

# 제목
st.title("🍚 두근두근 급식실")
st.subheader("12월 3일 (목) 오늘의 점심 메뉴")
st.write("오늘의 급식은 어떠신가요? 👍 또는 👎를 눌러 주세요!")

# 메뉴 이름과 사진 주소
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# 메뉴별 따봉과 역따봉 개수 저장
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"like": 0, "dislike": 0}
        for menu in menus
    }

# 따봉에서 역따봉을 뺀 점수 계산
scores = {
    menu: votes["like"] - votes["dislike"]
    for menu, votes in st.session_state.votes.items()
}

# 가장 높은 점수 찾기
max_score = max(scores.values())

# 인기 메뉴를 위쪽에 표시
st.divider()
st.subheader("🏆 오늘의 인기 메뉴")

if all(
    votes["like"] == 0 and votes["dislike"] == 0
    for votes in st.session_state.votes.values()
):
    st.write("아직 투표한 메뉴가 없어요!")
else:
    for menu, score in scores.items():
        if score == max_score:
            st.write(f"🏅 {menu} ({score}점)")

# 전체 투표 수 계산
total_like = sum(
    votes["like"] for votes in st.session_state.votes.values()
)

total_dislike = sum(
    votes["dislike"] for votes in st.session_state.votes.values()
)

st.info(f"👍 전체 따봉: {total_like}개")
st.info(f"👎 전체 역따봉: {total_dislike}개")

st.divider()

# 급식 메뉴 목록 표시
st.subheader("🍽️ 오늘의 급식")

for i, (menu, image_url) in enumerate(menus.items()):

    # 사진, 메뉴 이름, 투표 버튼을 배치
    col1, col2, col3, col4 = st.columns([1, 3, 1, 1])

    # 메뉴 사진 표시
    with col1:
        st.image(image_url, width=75)

    # 메뉴 이름 표시
    with col2:
        st.write("")
        st.write(f"**{menu}**")

    # 따봉 버튼
    with col3:
        if st.button(
            f"👍 {st.session_state.votes[menu]['like']}",
            key=f"like_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["like"] += 1
            st.rerun()

    # 역따봉 버튼
    with col4:
        if st.button(
            f"👎 {st.session_state.votes[menu]['dislike']}",
            key=f"dislike_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["dislike"] += 1
            st.rerun()
            
    st.divider()
