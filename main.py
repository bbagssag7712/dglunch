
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
st.write("마음에 드는 메뉴에는 👍, 별로인 메뉴에는 👎를 눌러 주세요!")

# 메뉴 목록
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 메뉴별 따봉과 역따봉 개수 저장
if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"like": 0, "dislike": 0}
        for menu in menus
    }

st.divider()

# 메뉴를 하나씩 화면에 표시
for i, menu in enumerate(menus):

    st.write(f"🍽️ **{menu}**")

    # 버튼을 나란히 배치
    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            f"👍 {st.session_state.votes[menu]['like']}",
            key=f"like_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["like"] += 1
            st.rerun()

    with col2:
        if st.button(
            f"👎 {st.session_state.votes[menu]['dislike']}",
            key=f"dislike_{i}",
            use_container_width=True
        ):
            st.session_state.votes[menu]["dislike"] += 1
            st.rerun()

    st.divider()

# 인기 메뉴 확인
st.subheader("🏆 오늘의 인기 메뉴")

# 따봉에서 역따봉을 뺀 점수 계산
scores = {
    menu: votes["like"] - votes["dislike"]
    for menu, votes in st.session_state.votes.items()
}

# 가장 높은 점수 찾기
max_score = max(scores.values())

if all(
    votes["like"] == 0 and votes["dislike"] == 0
    for votes in st.session_state.votes.values()
):
    st.write("아직 투표한 메뉴가 없어요!")
else:
    for menu, score in scores.items():
        if score == max_score:
            st.write(f"🏅 {menu} (점수: {score}점)")

# 전체 투표 수 계산
total_like = sum(
    votes["like"] for votes in st.session_state.votes.values()
)

total_dislike = sum(
    votes["dislike"] for votes in st.session_state.votes.values()
)

st.info(f"👍 전체 따봉: {total_like}개")
st.info(f"👎 전체 역따봉: {total_dislike}개")

