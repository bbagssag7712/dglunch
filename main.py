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
    flakes += f'<span class="snowflake" style="left:{left}%; animation-duration:{duration}s; animation-delay:{delay}s;">{symbol}</span>'

css = """
<style>
.stApp {
    background-color: #1b2a49;
}
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label {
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
