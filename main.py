import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍚",
    layout="centered"
)

# 🎄 크리스마스 배경 및 눈 내리는 효과
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        180deg,
        #102b35 0%,
        #183f45 50%,
        #102b35 100%
    );
    color: white;
}

.snow {
    position: fixed;
    top: -10px;
    color: white;
    font-size: 20px;
    pointer-events: none;
    z-index: 9999;
    animation: snowfall 8s linear infinite;
}

@keyframes snowfall {
    0% {
        transform: translateY(-10vh) rotate(0deg);
        opacity: 1;
    }
    100% {
        transform: translateY(110vh) rotate(360deg);
        opacity: 0.2;
    }
}
</style>

<div class="snow" style="left:5%; animation-delay:0s;">❄</div>
<div class="snow" style="left:15%; animation-delay:2s;">❅</div>
<div class="snow" style="left:25%; animation-delay:4s;">❄</div>
<div class="snow" style="left:35%; animation-delay:1s;">❅</div>
<div class="snow" style="left:45%; animation-delay:3s;">❄</div>
<div class="snow" style="left:55%; animation-delay:5s;">❅</div>
<div class="snow" style="left:65%; animation-delay:2s;">❄</div>
<div class="snow" style="left:75%; animation-delay:4s;">❅</div>
<div class="snow" style="left:85%; animation-delay:1s;">❄</div>
<div class="snow" style="left:95%; animation-delay:3s;">❅</div>
""", unsafe_allow_html=True)
