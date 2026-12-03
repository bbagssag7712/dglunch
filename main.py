import streamlit as st

# 화면 전체에 눈 내리기
st.markdown("""
<style>
/* 배경을 어둡게 해서 흰 눈이 보이게 하기 */
.stApp {
    background-color: #1b2a49;
}

/* 어두운 배경에서 글자가 보이도록 글자색 변경 */
.stApp h1, .stApp p, .stApp span, .stApp div {
    color: white;
}

.snow-layer {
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
    font-size: 18px;
    opacity: 0.85;
    animation: snowfall linear infinite;
}

@keyframes snowfall {
    0% {
        transform: translateY(-10vh) translateX(0);
    }
    100% {
        transform: translateY(110vh) translateX(40px);
    }
}
</style>

<div class="snow-layer">
    <span class="snowflake" style="left:3%; animation-duration:8s;">❄</span>
    <span class="snowflake" style="left:10%; animation-duration:12s; animation-delay:2s;">❅</span>
    <span class="snowflake" style="left:18%; animation-duration:9s; animation-delay:1s;">❄</span>
    <span class="snowflake" style="left:25%; animation-duration:14s;">❅</span>
    <span class="snowflake" style="left:33%; animation-duration:10s; animation-delay:3s;">❄</span>
    <span class="snowflake" style="left:42%; animation-duration:11s;">❅</span>
    <span class="snowflake" style="left:50%; animation-duration:8s; animation-delay:2s;">❄</span>
    <span class="snowflake" style="left:58%; animation-duration:13s;">❅</span>
    <span class="snowflake" style="left:66%; animation-duration:9s; animation-delay:1s;">❄</span>
    <span class="snowflake" style="left:74%; animation-duration:12s;">❅</span>
    <span class="snowflake" style="left:82%; animation-duration:10s; animation-delay:3s;">❄</span>
    <span class="snowflake" style="left:90%; animation-duration:14s;">❅</span>
    <span class="snowflake" style="left:97%; animation-duration:9s;">❄</span>
</div>
""", unsafe_allow_html=True)

st.title("당곡고 급식 정보")
st.write("눈이 내리는 화면입니다 ❄")
