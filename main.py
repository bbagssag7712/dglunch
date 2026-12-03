import streamlit as st
import streamlit.components.v1 as components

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

    <div class="snow snow1">❄</div>
    <div class="snow snow2">❅</div>
    <div class="snow snow3">❄</div>
    <div class="snow snow4">❅</div>
    <div class="snow snow5">❄</div>
    <div class="snow snow6">❅</div>
    <div class="snow snow7">❄</div>
    <div class="snow snow8">❅</div>
    <div class="snow snow9">❄</div>
    <div class="snow snow10">❅</div>
    <div class="snow snow11">❄</div>
    <div class="snow snow12">❅</div>
</div>

<style>
#christmas {
    position: relative;
    height: 280px;
    width: 100%;
    overflow: hidden;
    border-radius: 20px;
    background: linear-gradient(
        180deg,
        #071b35,
        #123d52,
        #28647a
    );
    text-align: center;
    color: white;
}

.lights {
    padding-top: 15px;
    font-size: 20px;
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

.snow {
    position: absolute;
    top: -30px;
    color: white;
    font-size: 22px;
    animation: fall linear infinite;
    pointer-events: none;
}

.snow1 {left:5%; animation-duration:5s;}
.snow2 {left:13%; animation-duration:7s;}
.snow3 {left:22%; animation-duration:6s;}
.snow4 {left:30%; animation-duration:8s;}
.snow5 {left:40%; animation-duration:5s;}
.snow6 {left:50%; animation-duration:7s;}
.snow7 {left:60%; animation-duration:6s;}
.snow8 {left:70%; animation-duration:9s;}
.snow9 {left:80%; animation-duration:5s;}
.snow10 {left:90%; animation-duration:7s;}
.snow11 {left:35%; animation-duration:9s;}
.snow12 {left:75%; animation-duration:6s;}

@keyframes fall {
    0% {
        transform: translateY(0) rotate(0deg);
        opacity: 0;
    }
    10% {opacity:1;}
    100% {
        transform: translateY(320px) rotate(360deg);
        opacity: 0.2;
    }
}

@keyframes blink {
    from {opacity:0.6;}
    to {opacity:1;}
}
</style>
""", height=300)
