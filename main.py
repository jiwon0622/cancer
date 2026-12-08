from pathlib import Path
import io
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib import font_manager

# ============================================================
# TUMOR LAB | Geometric tumor model
# ============================================================

st.set_page_config(
    page_title="TUMOR LAB | Geometric Analysis",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------
# 1. Korean font configuration
# -----------------------------
# Streamlit Cloud에서도 한글 그래프가 표시되도록 koreanize_matplotlib 사용.
# 수식은 Matplotlib mathtext 대신 일반 유니코드 텍스트로 표시하여
# mathtext 파싱 오류를 방지한다.
try:
    import koreanize_matplotlib  # noqa: F401
except ImportError:
    pass

installed_fonts = {f.name for f in font_manager.fontManager.ttflist}
font_candidates = [
    "NanumGothic",
    "Noto Sans CJK KR",
    "Noto Sans KR",
    "Malgun Gothic",
    "AppleGothic",
]
for candidate in font_candidates:
    if candidate in installed_fonts:
        plt.rcParams["font.family"] = candidate
        break

plt.rcParams["axes.unicode_minus"] = False

# -----------------------------
# 2. Palette / CSS
# -----------------------------
CREAM = "#EFE8DD"
SAGE = "#76ABA3"
CHARCOAL = "#303841"
ORANGE = "#FF5722"
INK = "#303841"
MUTED = "#66716F"
PALE_SAGE = "#E0EBE7"
WHITE = "#FAF8F4"

st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;500;600;700;800&display=swap');

:root {
    --cream: #EFE8DD;
    --sage: #76ABA3;
    --charcoal: #303841;
    --orange: #FF5722;
}
html, body, [class*="css"] {
    font-family: 'Noto Sans KR', 'Malgun Gothic', sans-serif;
}
.stApp {
    background: var(--cream);
    color: var(--charcoal);
}
[data-testid="stHeader"] {
    background: rgba(239,232,221,.92);
}
[data-testid="stSidebar"] {display:none;}
.block-container {
    max-width: 1320px;
    padding: 1.6rem 2.5rem 4rem;
}
.hero {
    background: var(--charcoal);
    color: var(--cream);
    padding: 34px 38px 31px;
    border-radius: 3px;
    position: relative;
    overflow: hidden;
    margin: 10px 0 26px;
}
.hero:after {
    content: "";
    position: absolute;
    width: 310px; height: 310px;
    right: -65px; top: -115px;
    border: 1px solid rgba(118,171,163,.55);
