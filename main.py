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
    (m1, "DIFFUSION DISTANCE / d", f"{diffusion_d:,}", "μm", "입력한 산소 확산 거리"),
    (m2, "50% CORE THRESHOLD / r₅₀", f"{r_half:,.1f}", "μm", "중심부 비율이 50%가 되는 반지름"),
    (m3, "RADIUS RANGE / r", f"{r_min:,}–{r_max:,}", "μm", "현재 분석에 적용되는 반지름 범위"),
]
for col, label, value, unit, foot in metrics:
    with col:
        st.html(f"""
        <div class="metric-card">
          <div class="metric-label">{label}</div>
          <div class="metric-number">{value}<span class="metric-unit">{unit}</span></div>
          <div class="metric-foot">{foot}</div>
        </div>
        """)

if r_max <= diffusion_d:
    st.info("현재 설정한 모든 종양 반지름이 확산 거리 이하입니다. 따라서 이 기하학적 모델에서는 중심부 비율이 0%로 계산됩니다.")
else:
    st.html(f"""
    <div class="note-box">
      현재 확산 거리 d = <b>{diffusion_d:,} μm</b>입니다.
      r ≤ d인 구간에서는 기하학적 중심부가 형성되지 않으며,
      r &gt; d부터 중심부 비율이 증가합니다.
      단, 이는 실제 조직의 산소 농도를 직접 예측한 결과가 아닙니다.
    </div>
    """)

# -----------------------------
# 7. Charts
# -----------------------------
st.markdown('<div class="section-kicker">03 / MODEL VISUALIZATION</div><div class="section-title">종양 크기에 따른 기하학적 변화</div><div class="section-rule"></div>', unsafe_allow_html=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",  # English chart labels use a standard Latin font
    "figure.facecolor": CREAM,
    "axes.facecolor": WHITE,
    "axes.edgecolor": "#C7C2B8",
    "axes.labelcolor": CHARCOAL,
    "xtick.color": "#59635F",
    "ytick.color": "#59635F",
    "text.color": CHARCOAL,
    "grid.color": "#D9D4CA",
    "font.size": 9,
})

fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
fig.patch.set_facecolor(CREAM)

# Graph A: surface-to-volume ratio
ax = axes[0]
ax.plot(r, sv_ratio, color=SAGE, linewidth=2.8)
ax.fill_between(r, sv_ratio, color=SAGE, alpha=.18)
ax.set_title("(A) Surface Area / Volume Ratio", fontsize=12, color=CHARCOAL, pad=14)
ax.set_xlabel("Tumor Radius r (um)", labelpad=9)
ax.set_ylabel("Surface Area / Volume (1/um)", labelpad=9)
ax.text(
    .06, .13, "S/V = 3/r",
    transform=ax.transAxes, color=CHARCOAL, fontsize=12,
    bbox=dict(boxstyle="round,pad=.45", facecolor=PALE_SAGE, edgecolor="none")
)
ax.grid(alpha=.75, linestyle=":")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Graph B: geometric core fraction
ax = axes[1]
ax.plot(r, core_fraction, color=ORANGE, linewidth=2.8)
ax.fill_between(r, core_fraction, color=ORANGE, alpha=.13)
if r_min <= diffusion_d <= r_max:
    ax.axvline(diffusion_d, color=SAGE, linestyle="--", linewidth=1.5)
    ax.annotate(
        f"d = {diffusion_d:,} um",
        xy=(diffusion_d, 0), xytext=(8, 14),
        textcoords="offset points", color=CHARCOAL, fontsize=9
    )
ax.axhline(50, color="#929B96", linestyle=":", linewidth=1)
ax.set_title("(B) Geometric Core Volume Fraction", fontsize=12, color=CHARCOAL, pad=14)
ax.set_xlabel("Tumor Radius r (um)", labelpad=9)
ax.set_ylabel("Core Volume Fraction (%)", labelpad=9)
ax.set_ylim(0, 100)
ax.text(
    .06, .13, "f = ((r - d) / r)^3 x 100",
    transform=ax.transAxes, color=CHARCOAL, fontsize=10,
    bbox=dict(boxstyle="round,pad=.45", facecolor="#F8E2D9", edgecolor="none")
)
ax.grid(alpha=.75, linestyle=":")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Apply the selected font to all chart text. No mathtext is used in labels.
for axis in axes:
    axis.title.set_fontsize(12)
    for tick in axis.get_xticklabels() + axis.get_yticklabels():
        tick.set_fontsize(8.5)

fig.tight_layout(pad=2.4)
st.pyplot(fig, use_container_width=True)

# -----------------------------
# 8. Numerical table and downloads
# -----------------------------
st.markdown('<div class="section-kicker">04 / NUMERICAL INSPECTION</div><div class="section-title">주요 반지름별 계산 데이터</div><div class="section-rule"></div>', unsafe_allow_html=True)

sample_radii = [100, 200, 500, 1000]
table_rows = []
for rr in sample_radii:
    cf = (max(rr - diffusion_d, 0) / rr) ** 3 * 100
    table_rows.append({
        "종양 반지름 (μm)": rr,
        "S/V (1/μm)": round(3 / rr, 5),
        "중심부 비율 (%)": round(cf, 2),
    })
st.dataframe(table_rows, use_container_width=True, hide_index=True)

d1, d2, _ = st.columns([1, 1, 2])
with d1:
    png_buffer = io.BytesIO()
    fig.savefig(png_buffer, format="png", dpi=220, bbox_inches="tight", facecolor=fig.get_facecolor())
    png_buffer.seek(0)
    st.download_button(
        "그래프 PNG 다운로드",
        data=png_buffer,
        file_name="tumor_sv_model.png",
        mime="image/png",
        use_container_width=True,
    )
with d2:
    csv_buffer = io.StringIO()
    np.savetxt(
        csv_buffer,
        np.column_stack([r, sv_ratio, core_fraction]),
        delimiter=",",
        header="Tumor_radius_um,Surface_area_volume_ratio,Core_fraction_percent",
        comments="",
        fmt="%.6f",
    )
    st.download_button(
        "전체 계산 데이터 CSV 다운로드",
        data=csv_buffer.getvalue(),
        file_name="tumor_simulation_data.csv",
        mime="text/csv",
        use_container_width=True,
    )
plt.close(fig)

# -----------------------------
# 9. Assumptions and limitations
# -----------------------------
st.markdown('<div class="section-kicker">05 / RESEARCH NOTES</div><div class="section-title">모델의 가정과 해석 범위</div><div class="section-rule"></div>', unsafe_allow_html=True)

left, right = st.columns([1.35, 1])
with left:
    st.html("""
    <div class="formula-card">
      <div class="formula-label">GEOMETRIC EQUATIONS</div>
      <div class="formula">S / V = 3 / r</div>
      <div class="formula">f = ((r − d) / r)³ × 100</div>
      <div style="color:#B9C5C0;font-size:10px;margin-top:9px;">
        r &gt; d일 때 적용하며, r ≤ d이면 f = 0
      </div>
    </div>
    <div style="height:12px"></div>
    <div class="note-box">
      <b>모델의 가정</b><br>
      01. 종양을 완전한 구형으로 가정합니다.<br>
      02. 산소가 표면에서 내부 방향으로 일정 거리 d만큼 확산한다고 가정합니다.<br>
      03. 산소 확산 거리는 종양 크기와 무관하게 일정하다고 가정합니다.<br>
      04. 중심부 영역은 반지름 r − d인 구로 근사합니다.
    </div>
    """)
with right:
    st.html("""
    <div style="background:#FAF8F4;border:1px solid rgba(48,56,65,.14);padding:20px;height:100%;">
      <div class="formula-label" style="color:#668F88;">INTERPRETATION BOUNDARY</div>
      <div style="font-size:14px;font-weight:700;color:#303841;margin:8px 0 12px;">
        기하학적 중심부 ≠ 실제 저산소 영역
      </div>
      <div style="font-size:12px;line-height:1.95;color:#59635F;">
        이 모델은 실제 산소 농도, 혈관 분포, 세포의 산소 소비율 또는 괴사 여부를 직접 계산하지 않습니다.
        따라서 계산된 중심부는 산소 공급이 제한될 가능성이 있는 <b>기하학적 영역</b>이며,
        실제 저산소 영역이나 괴사 영역과 동일하다고 단정할 수 없습니다.
      </div>
      <div style="height:18px"></div>
      <div style="height:5px;background:#76ABA3;width:100%;"></div>
      <div style="height:5px;background:#303841;width:68%;margin-top:5px;"></div>
      <div style="height:5px;background:#FF5722;width:38%;margin-top:5px;"></div>
    </div>
    """)

st.markdown("""
<div class="footer">
  <span>TUMOR LAB — GEOMETRIC MODELING</span>
  <span>EDUCATIONAL SIMULATION · NOT A CLINICAL PREDICTION TOOL</span>
</div>
""", unsafe_allow_html=True)
