    border-radius: 50%;
    box-shadow: 0 0 0 28px rgba(118,171,163,.07),
                0 0 0 58px rgba(118,171,163,.05);
}
.hero-kicker, .eyebrow, .mono {
    font-family: 'DM Mono', monospace;
    letter-spacing: .13em;
}
.hero-kicker {
    color: var(--sage);
    font-size: 10px;
    margin-bottom: 17px;
}
.hero h1 {
    font-family: 'Manrope', 'Noto Sans KR', sans-serif;
    color: var(--cream);
    font-size: clamp(30px, 4.2vw, 52px);
    line-height: 1.12;
    letter-spacing: -.045em;
    margin: 0 0 13px;
    font-weight: 800;
}
.hero-desc {
    color: #D5D7D2;
    font-size: 13px;
    line-height: 1.9;
    max-width: 690px;
    margin: 0;
}
.hero-index {
    margin-top: 25px;
    padding-top: 13px;
    border-top: 1px solid rgba(239,232,221,.2);
    color: #C4CDC8;
    font: 10px 'DM Mono', monospace;
    letter-spacing: .1em;
}
.topline {
    display:flex; justify-content:space-between; align-items:center;
    border-bottom: 1px solid rgba(48,56,65,.22);
    padding: 3px 0 15px;
}
.brand {
    color: var(--charcoal); font-weight:800;
    letter-spacing:.16em; font-size:13px;
}
.brand-mark {
    display:inline-flex; align-items:center; justify-content:center;
    width:27px; height:27px; border-radius:50%;
    background:var(--sage); color:var(--charcoal);
    margin-right:9px; font-size:15px;
}
.topmeta {
    color:#6E7773; font:10px 'DM Mono',monospace;
    letter-spacing:.1em;
}
.section-kicker {
    color:#668F88; font:10px 'DM Mono',monospace;
    letter-spacing:.16em; margin:30px 0 5px;
}
.section-title {
    color:var(--charcoal); font-size:21px; font-weight:750;
    letter-spacing:-.035em; margin-bottom:14px;
}
.section-rule {height:1px;background:rgba(48,56,65,.2);margin-bottom:17px;}
.metric-card {
    background:#FAF8F4; border:1px solid rgba(48,56,65,.14);
    padding:18px 19px; min-height:116px;
}
.metric-label {
    color:#77817D; font:10px 'DM Mono',monospace;
    letter-spacing:.12em; margin-bottom:10px;
}
.metric-number {
    color:var(--charcoal); font:700 27px 'Manrope',sans-serif;
}
.metric-unit {color:#71817B;font-size:11px;margin-left:5px;}
.metric-foot {color:#7B8580;font-size:10px;margin-top:8px;}
.note-box {
    background:#E0EBE7; border-left:3px solid #76ABA3;
    padding:13px 16px; color:#455650; font-size:12px;
    line-height:1.8; margin:12px 0 5px;
}
.formula-card {
    background:#303841; color:#EFE8DD;
    padding:19px 21px; border-radius:2px;
}
.formula-label {
    color:#9DC5BC; font:10px 'DM Mono',monospace;
    letter-spacing:.14em; margin-bottom:9px;
}
.formula {
    color:#FAF8F4; font:18px 'Manrope',sans-serif;
    margin:7px 0;
}
.small-muted {color:#79837F;font-size:10px;line-height:1.7;}
.footer {
    border-top:1px solid rgba(48,56,65,.2);
    margin-top:42px; padding-top:14px;
    display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;
    color:#77817D; font:9px 'DM Mono',monospace; letter-spacing:.1em;
}
div[data-testid="stNumberInput"] input {
    background:#FAF8F4; color:#303841; border-color:#B9C9C2;
}
div[data-testid="stNumberInput"] label {
    color:#46534F; font-size:12px; font-weight:600;
}
.stDownloadButton button {
    background:#303841; color:#EFE8DD; border:1px solid #303841;
    border-radius:2px; font-size:12px;
}
.stDownloadButton button:hover {
    background:#76ABA3; color:#303841; border-color:#76ABA3;
}
div[data-testid="stAlert"] {
    background:#E0EBE7; color:#303841; border:1px solid #B7D0C8;
}
@media(max-width:760px) {
    .block-container {padding:1rem 1rem 3rem;}
    .hero {padding:27px 23px;}
    .topmeta {display:none;}
}
</style>
""")

# -----------------------------
# 3. Header and hero
# -----------------------------
st.html("""
<div class="topline">
  <div class="brand"><span class="brand-mark">◉</span>TUMOR LAB
    <span style="font-weight:400;color:#78837F"> / RESEARCH INTERFACE</span>
  </div>
  <div class="topmeta">COMPUTATIONAL BIOLOGY &nbsp;·&nbsp; MODEL 01</div>
</div>
<div class="hero">
  <div class="hero-kicker">COMPUTATIONAL ONCOLOGY / GEOMETRIC MODELING</div>
  <h1>Tumor Growth<br> &amp; Oxygen Diffusion</h1>
  <p class="hero-desc">
    종양을 구형 구조로 단순화하여 크기 변화에 따른 표면적·부피 관계와
    산소 공급이 제한될 수 있는 중심부의 기하학적 비율을 분석합니다.
    변수를 조정하고 모델의 변화를 확인해 보세요.
  </p>
  <div class="hero-index">01 — SPHERICAL GEOMETRY &nbsp;&nbsp; / &nbsp;&nbsp; 02 — O₂ DIFFUSION</div>
</div>
""")

# -----------------------------
# 4. Parameters
# -----------------------------
st.markdown('<div class="section-kicker">01 / MODEL PARAMETERS</div><div class="section-title">시뮬레이션 조건 설정</div><div class="section-rule"></div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
with c1:
    diffusion_d = st.number_input(
        "산소 확산 거리 d (μm)", min_value=1, max_value=2000,
        value=150, step=10,
        help="150 μm는 예시용 가정값입니다. 실제 적용 시에는 참고 문헌과 실험 조건을 확인하세요."
    )
with c2:
    r_min = st.number_input("최소 종양 반지름 (μm)", min_value=1, max_value=9998, value=10, step=1)
with c3:
    r_max = st.number_input("최대 종양 반지름 (μm)", min_value=2, max_value=10000, value=1000, step=10)

if r_min >= r_max:
    st.error("최대 반지름은 최소 반지름보다 커야 합니다.")
    st.stop()

st.caption("DEFAULT d = 150 μm · 예시용 가정값이며 실측·논문값이 아닙니다.")

# -----------------------------
# 5. Calculations
# -----------------------------
r = np.linspace(float(r_min), float(r_max), 500)
surface_area = 4 * np.pi * r**2
volume = (4 / 3) * np.pi * r**3
sv_ratio = surface_area / volume
core_r = np.clip(r - diffusion_d, 0, None)
core_fraction = (core_r / r) ** 3 * 100

assert np.allclose(sv_ratio, 3 / r)

r_half = diffusion_d / (1 - 0.5 ** (1 / 3))

# -----------------------------
# 6. Readout metrics
# -----------------------------
st.markdown('<div class="section-kicker">02 / LIVE READOUT</div><div class="section-title">핵심 분석 결과</div><div class="section-rule"></div>', unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
metrics = [
