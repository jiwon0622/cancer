
import io
import base64
from pathlib import Path

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.font_manager import FontProperties


# ============================================================
# 0. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="TUMOR LAB | Geometric Model",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"


# ============================================================
# 1. KOREAN FONT CONFIGURATION
# ============================================================

KOREAN_FONT = None

try:
    import koreanize_matplotlib

    # koreanize_matplotlib이 설정한 폰트를 명시적으로 적용
    installed_fonts = {
        f.name for f in font_manager.fontManager.ttflist
    }

    font_candidates = [
        "NanumGothic",
        "Noto Sans CJK KR",
        "Noto Sans KR",
        "Malgun Gothic",
        "AppleGothic",
    ]

    for font_name in font_candidates:
        if font_name in installed_fonts:
            font_path = font_manager.findfont(
                FontProperties(family=font_name),
                fallback_to_default=False
            )
            KOREAN_FONT = FontProperties(fname=font_path)
            plt.rcParams["font.family"] = font_name
            break

except Exception:
    KOREAN_FONT = None

plt.rcParams["axes.unicode_minus"] = False


def korean_font():
    """그래프에 사용할 한글 폰트 반환"""
    if KOREAN_FONT is not None:
        return {"fontproperties": KOREAN_FONT}
    return {}


# ============================================================
# 2. WEB DESIGN
# ============================================================

st.markdown(
    """
    <style>

    @import url(
    'https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;500;600;700;800&display=swap'
    );

    :root {
        --ink: #eaf2f8;
        --muted: #9aafbf;
        --cyan: #77d8e8;
        --line: rgba(169, 207, 222, .18);
    }

    html, body, [class*="css"] {
        font-family: 'Noto Sans KR', 'Malgun Gothic',
                     'AppleGothic', sans-serif !important;
    }

    .stApp {
        background:
        radial-gradient(
            ellipse at 78% 7%,
            rgba(26, 104, 137, .22),
            transparent 34%
        ),
        radial-gradient(
            ellipse at 5% 34%,
            rgba(28, 74, 103, .18),
            transparent 32%
        ),
        #07131e;

        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(5, 15, 24, .35);
    }

    [data-testid="stSidebar"] {
        display: none;
    }

    .block-container {
        max-width: 1440px;
        padding: 1.2rem 3.2rem 4rem 3.2rem;
    }

    /* TOP HEADER */

    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 9px 0 18px;
        border-bottom: 1px solid var(--line);
        margin-bottom: 22px;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 12px;
        color: #f1f7fb;
        font-size: 14px;
        font-weight: 800;
        letter-spacing: .16em;
    }

    .brand-mark {
        width: 31px;
        height: 31px;
        border: 1px solid rgba(119,216,232,.7);
        border-radius: 50%;
        display: grid;
        place-items: center;
        color: var(--cyan);
        font-size: 17px;
    }

    .top-meta {
        color: #9bb0c0;
        font-family: 'DM Mono', monospace;
        font-size: 10px;
        letter-spacing: .12em;
    }

    /* HERO */

    .hero {
        position: relative;
        overflow: hidden;
        border: 1px solid var(--line);
        border-radius: 5px;
        min-height: 360px;
        margin-bottom: 25px;
        background: #0b1b29;
    }

    .hero-img {
        position: absolute;
        inset: 0;
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: center 48%;
        opacity: .55;
        filter: saturate(.72) contrast(1.08);
    }

    .hero-shade {
        position: absolute;
        inset: 0;
        background:
        linear-gradient(
            90deg,
            rgba(4,14,23,.96) 0%,
            rgba(4,14,23,.82) 43%,
            rgba(4,14,23,.18) 100%
        );
    }

    .hero-content {
        position: relative;
        z-index: 1;
        padding: 49px 52px 42px;
        max-width: 760px;
    }

    .eyebrow {
        color: var(--cyan);
        font-family: 'DM Mono', monospace;
        font-size: 10px;
        letter-spacing: .22em;
        margin-bottom: 18px;
    }

    .hero h1 {
        color: #f4f8fb;
        font-family: 'Manrope', sans-serif !important;
        font-size: clamp(35px, 5vw, 62px);
        line-height: 1.03;
        letter-spacing: -.055em;
        margin: 0 0 17px;
        font-weight: 800;
    }

    .hero p {
        color: #c0d0dc;
        font-family: 'Noto Sans KR', sans-serif !important;
        font-size: 14px;
        line-height: 1.85;
        max-width: 580px;
    }

    .hero-index {
        display: inline-flex;
        gap: 12px;
        align-items: center;
        border-top: 1px solid rgba(180,220,232,.32);
        margin-top: 28px;
        padding-top: 14px;
        color: #d2e0e9;
        font-family: 'DM Mono', monospace;
        font-size: 10px;
    }

    /* SECTION HEADINGS */

    .section-head {
        display: flex;
        justify-content: space-between;
        align-items: end;
        border-bottom: 1px solid var(--line);
        padding-bottom: 12px;
        margin: 31px 0 17px;
    }

    .section-kicker {
        color: var(--cyan);
        font-family: 'DM Mono', monospace;
        font-size: 10px;
        letter-spacing: .18em;
        margin-bottom: 7px;
    }

    /* 핵심: 한글 제목 폰트를 명시적으로 고정 */

    .section-title {
        color: #edf5fa;
        font-family: 'Noto Sans KR', 'Malgun Gothic',
                     'AppleGothic', sans-serif !important;
        font-size: 20px;
        font-weight: 700;
        letter-spacing: -.03em;
        word-break: keep-all;
    }

    .section-note {
        color: #8fa7b8;
        font-family: 'DM Mono', monospace;
        font-size: 10px;
        letter-spacing: .08em;
        text-align: right;
    }

    /* RESULT PANELS */

    .panel {
        background: linear-gradient(
            145deg,
            rgba(18,42,59,.92),
            rgba(9,25,38,.86)
        );
        border: 1px solid var(--line);
        border-radius: 4px;
        padding: 19px 21px;
        min-height: 100%;
    }

    .panel-label {
        color: #9bb2c1;
        font-family: 'DM Mono', monospace;
        font-size: 10px;
        letter-spacing: .15em;
        margin-bottom: 10px;
    }

    .metric-value {
        color: #f1f8fb;
        font-size: 27px;
        font-weight: 700;
        letter-spacing: -.04em;
    }

    .metric-unit {
        color: #8ca7b8;
        font-size: 11px;
        margin-left: 5px;
    }

    .metric-foot {
        color: #7f9aaa;
        font-size: 11px;
        margin-top: 8px;
    }

    /* INPUTS */

    .stNumberInput label {
        color: #c9d8e2 !important;
        font-family: 'Noto Sans KR', sans-serif !important;
        font-size: 12px !important;
    }

    [data-testid="stNumberInput"] input {
        background: #081a27 !important;
        color: #f0f7fa !important;
        border: 1px solid rgba(144,190,207,.32) !important;
        border-radius: 3px !important;
    }

    [data-testid="stNumberInput"] button {
        background: #112c3d !important;
        color: #c6eaf0 !important;
    }

    /* TABLE AND BUTTONS */

    [data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        border-radius: 4px;
        overflow: hidden;
    }

    .stDownloadButton button {
        background: transparent !important;
        color: #bfeaf0 !important;
        border: 1px solid rgba(119,216,232,.45) !important;
        border-radius: 2px !important;
        font-size: 12px !important;
    }

    .stDownloadButton button:hover {
        background: rgba(119,216,232,.10) !important;
        border-color: #77d8e8 !important;
    }

    [data-testid="stAlert"] {
        background: rgba(31,76,91,.28) !important;
        border: 1px solid rgba(119,216,232,.22) !important;
        color: #d7e8ee !important;
    }

    /* LAB IMAGE */

    .lab-photo {
        width: 100%;
        height: 205px;
        object-fit: cover;
        display: block;
        border: 1px solid var(--line);
        filter: saturate(.68) contrast(1.02);
    }

    .photo-caption {
        color: #8ea8b8;
        font-family: 'DM Mono', monospace;
        font-size: 9px;
        letter-spacing: .12em;
        margin-top: 8px;
    }

    .method {
        color: #b4c6d1;
        font-family: 'Noto Sans KR', sans-serif !important;
        font-size: 12px;
        line-height: 1.9;
        border-left: 2px solid rgba(119,216,232,.55);
        padding-left: 15px;
    }

    .footer {
        border-top: 1px solid var(--line);
        margin-top: 42px;
        padding-top: 16px;
        display: flex;
        justify-content: space-between;
        gap: 12px;
        flex-wrap: wrap;
        color: #70899a;
        font-family: 'DM Mono', monospace;
        font-size: 9px;
        letter-spacing: .12em;
    }

    @media (max-width: 800px) {
        .block-container {
            padding: .8rem 1rem 3rem;
        }

        .hero-content {
            padding: 34px 25px;
        }

        .hero {
            min-height: 390px;
        }

        .top-meta, .section-note {
            display: none;
        }
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 3. HEADER + HERO IMAGE
# ============================================================

microscope_path = ASSETS / "microscope.webp"
chemist_path = ASSETS / "laboratory.webp"


def image_to_base64(path):
    if path.exists():
        return base64.b64encode(path.read_bytes()).decode()
    return ""


hero_image = image_to_base64(microscope_path)

st.markdown(
    """
    <div class="topbar">
        <div class="brand">
            <span class="brand-mark">◉</span>
            TUMOR LAB
            <span style="color:#668497;font-weight:400">
                / RESEARCH INTERFACE
            </span>
        </div>

        <div class="top-meta">
            GEOMETRIC MODELING · OXYGEN DIFFUSION · v1.0
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <section class="hero">
        <img class="hero-img" src="data:image/webp;base64,{hero_image}">

        <div class="hero-shade"></div>

        <div class="hero-content">
            <div class="eyebrow">
                COMPUTATIONAL ONCOLOGY / MODULE 01
            </div>

            <h1>Inside the<br>Growing Tumor.</h1>

            <p>
                종양을 구형 구조로 단순화하여 크기 변화에 따른
                표면적·부피 관계와 산소 공급 제한 중심부의
                기하학적 변화를 분석합니다.
                변수를 조정하고 두 모델의 변화를 실시간으로 관찰하세요.
            </p>

            <div class="hero-index">
                <span>01 — SPHERICAL GEOMETRY</span>
                <span style="color:#77d8e8">●</span>
                <span>O₂ DIFFUSION MODEL</span>
            </div>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 4. SECTION HEADING FUNCTION
# ============================================================

def section_heading(number, english, korean, note):
    st.markdown(
        f"""
        <div class="section-head">
            <div>
                <div class="section-kicker">
                    {number} / {english}
                </div>

                <div class="section-title">
                    {korean}
                </div>
            </div>

            <div class="section-note">
                {note}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 5. EXPERIMENTAL PARAMETERS
# ============================================================

section_heading(
    "01",
    "EXPERIMENTAL PARAMETERS",
    "시뮬레이션 조건 설정",
    "ADJUST INPUTS TO UPDATE THE MODEL",
)

p1, p2, p3 = st.columns([1.15, 1, 1])

with p1:
    diffusion_d = st.number_input(
        "산소 확산 거리 d (μm)",
        min_value=1,
        max_value=2000,
        value=150,
        step=10,
        help="150 μm는 예시용 가정값입니다. 실제 적용 시 논문과 실험 조건을 확인하세요.",
    )

with p2:
    r_min = st.number_input(
        "최소 종양 반지름 (μm)",
        min_value=1,
        max_value=9999,
        value=10,
        step=1,
    )

with p3:
    r_max = st.number_input(
        "최대 종양 반지름 (μm)",
        min_value=2,
        max_value=10000,
        value=1000,
        step=10,
    )

if r_min >= r_max:
    st.error("최대 반지름은 최소 반지름보다 커야 합니다.")
    st.stop()

st.markdown(
    """
    <div style="
        color:#7894a5;
        font-family:'DM Mono',monospace;
        font-size:9px;
        letter-spacing:.12em;
    ">
        DEFAULT DIFFUSION DISTANCE: 150 μm
        — ASSUMPTION ONLY
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 6. MATHEMATICAL MODEL
# ============================================================

r = np.linspace(r_min, r_max, 500)

# Surface area
surface_area = 4 * np.pi * r**2

# Volume
volume = (4 / 3) * np.pi * r**3

# Surface area / volume ratio
sv_ratio = surface_area / volume

# Geometric core radius
core_r = np.clip(r - diffusion_d, 0, None)

# Core volume fraction (%)
core_fraction = (core_r / r) ** 3 * 100

# Verification
assert np.allclose(sv_ratio, 3 / r)

# Radius at which core fraction reaches 50%
r_half = diffusion_d / (1 - 0.5 ** (1 / 3))


# ============================================================
# 7. ANALYSIS RESULTS
# ============================================================

section_heading(
    "02",
    "LIVE READOUT",
    "핵심 분석 결과",
    "CALCULATED FROM CURRENT PARAMETERS",
)

m1, m2, m3 = st.columns(3)

with m1:
    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-label">
                DIFFUSION DISTANCE / d
            </div>

            <div class="metric-value">
                {diffusion_d:,}
                <span class="metric-unit">μm</span>
            </div>

            <div class="metric-foot">
                입력된 산소 확산 거리
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with m2:
    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-label">
                50% CORE THRESHOLD / r₅₀
            </div>

            <div class="metric-value">
                {r_half:,.1f}
                <span class="metric-unit">μm</span>
            </div>

            <div class="metric-foot">
                중심부 비율이 50%가 되는 반지름
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with m3:
    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-label">
                RADIUS RANGE / r
            </div>

            <div class="metric-value">
                {r_min:,}–{r_max:,}
                <span class="metric-unit">μm</span>
            </div>

            <div class="metric-foot">
                현재 그래프에 적용되는 반지름 범위
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.info(
    f"현재 설정에서 r ≤ {diffusion_d:,} μm이면 "
    "이 기하학적 모델의 중심부 비율은 0%입니다. "
    "이는 실제 조직의 산소 농도가 충분하다는 뜻이 아니라, "
    "설정한 확산 거리 안에 종양 전체가 포함된다는 모델상의 결과입니다."
)


# ============================================================
# 8. GRAPH VISUALIZATION
# ============================================================

section_heading(
    "03",
    "MODEL VISUALIZATION",
    "종양 크기에 따른 기하학적 변화",
    "500 SAMPLING POINTS · REAL-TIME PLOT",
)

plt.rcParams.update({
    "figure.facecolor": "#0b1c29",
    "axes.facecolor": "#0d2231",
    "axes.edgecolor": "#365366",
    "axes.labelcolor": "#b7cbd7",
    "xtick.color": "#91a9b8",
    "ytick.color": "#91a9b8",
    "text.color": "#e8f2f7",
    "grid.color": "#365366",
    "font.size": 9,
})

fig, axes = plt.subplots(
    1, 2,
    figsize=(13, 4.8)
)

fig.patch.set_facecolor("#0b1c29")


# -------------------------
# GRAPH A: S/V RATIO
# -------------------------

ax = axes[0]

ax.plot(
    r,
    sv_ratio,
    color="#75d6e6",
    linewidth=2.6
)

ax.fill_between(
    r,
    sv_ratio,
    color="#75d6e6",
    alpha=.09
)

ax.set_title(
    "(A) 표면적 / 부피 비",
    color="#eaf4f8",
    fontsize=12,
    pad=15,
    **korean_font()
)

ax.set_xlabel(
    "종양 반지름 r (μm)",
    **korean_font()
)

ax.set_ylabel(
    "표면적 / 부피 비 (1/μm)",
    **korean_font()
)

ax.text(
    .06,
    .12,
    r"$S/V = 3/r$",
    transform=ax.transAxes,
    color="#9ce7ef",
    fontsize=15,
    bbox=dict(
        facecolor="#102c3c",
        edgecolor="#31566a",
        alpha=.9,
        boxstyle="square,pad=.4"
    )
)

ax.grid(alpha=.32, linestyle="--")

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)


# -------------------------
# GRAPH B: CORE FRACTION
# -------------------------

ax = axes[1]

ax.plot(
    r,
    core_fraction,
    color="#ef8d79",
    linewidth=2.6
)

ax.fill_between(
    r,
    core_fraction,
    color="#ef8d79",
    alpha=.10
)

ax.axvline(
    diffusion_d,
    color="#b5c4cc",
    linestyle="--",
    linewidth=1.1,
    alpha=.8
)

ax.axhline(
    50,
    color="#9ab0bd",
    linestyle=":",
    linewidth=.9,
    alpha=.7
)

ax.text(
    .05,
    .88,
    f"d = {diffusion_d:,} μm",
    transform=ax.transAxes,
    color="#b9cbd4",
    fontsize=9
)

ax.set_title(
    "(B) 기하학적 중심부 비율",
    color="#eaf4f8",
    fontsize=12,
    pad=15,
    **korean_font()
)

ax.set_xlabel(
    "종양 반지름 r (μm)",
    **korean_font()
)

ax.set_ylabel(
    "중심부 부피 비율 (%)",
    **korean_font()
)

ax.set_ylim(0, 100)

ax.text(
    .06,
    .12,
    r"$((r-d)/r)^3 \times 100$",
    transform=ax.transAxes,
    color="#ffc0b1",
    fontsize=13,
    bbox=dict(
        facecolor="#2a2830",
        edgecolor="#64464a",
        alpha=.9,
        boxstyle="square,pad=.4"
    )
)

ax.grid(alpha=.32, linestyle="--")

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)


# 한글 폰트 적용: 눈금에도 명시적으로 지정
for ax in axes:
    for label in ax.get_xticklabels():
        if KOREAN_FONT:
            label.set_fontproperties(KOREAN_FONT)

    for label in ax.get_yticklabels():
        if KOREAN_FONT:
            label.set_fontproperties(KOREAN_FONT)

fig.tight_layout(pad=2.2)

st.pyplot(
    fig,
    use_container_width=True
)


# ============================================================
# 9. NUMERICAL DATA TABLE
# ============================================================

section_heading(
    "04",
    "NUMERICAL INSPECTION",
    "주요 반지름별 계산 데이터",
    "REFERENCE RADII",
)

sample_r = [100, 200, 500, 1000]

result_data = []

for rr in sample_r:

    cf = (
        max(rr - diffusion_d, 0) / rr
    ) ** 3 * 100

    result_data.append({
        "종양 반지름 (μm)": rr,
        "S/V (1/μm)": round(3 / rr, 5),
        "중심부 비율 (%)": round(cf, 2),
    })

st.dataframe(
    result_data,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# 10. DOWNLOAD PNG AND CSV
# ============================================================

download_col1, download_col2, _ = st.columns([1, 1, 2])

with download_col1:

    png_buffer = io.BytesIO()

    fig.savefig(
        png_buffer,
        format="png",
        dpi=220,
        bbox_inches="tight",
        facecolor=fig.get_facecolor()
    )

    png_buffer.seek(0)

    st.download_button(
        "↓ 그래프 PNG 다운로드",
        data=png_buffer,
        file_name="tumor_sv_model.png",
        mime="image/png",
        use_container_width=True
    )

with download_col2:

    csv_data = np.column_stack([
        r,
        sv_ratio,
        core_fraction
    ])

    csv_buffer = io.StringIO()

    np.savetxt(
        csv_buffer,
        csv_data,
        delimiter=",",
        header=(
            "Tumor_radius_um,"
            "Surface_area_volume_ratio,"
            "Core_fraction_percent"
        ),
        comments="",
        fmt="%.6f"
    )

    st.download_button(
        "↓ 전체 계산 데이터 CSV",
        data=csv_buffer.getvalue(),
        file_name="tumor_simulation_data.csv",
        mime="text/csv",
        use_container_width=True
    )

plt.close(fig)


# ============================================================
# 11. MODEL ASSUMPTIONS AND LIMITATIONS
# ============================================================

section_heading(
    "05",
    "RESEARCH NOTES",
    "모델의 가정과 해석 범위",
    "READ BEFORE INTERPRETATION",
)

note_col, photo_col = st.columns([1.35, 1])

with note_col:

    st.markdown(
        """
        <div class="panel">

            <div class="panel-label">
                MODEL ASSUMPTIONS
            </div>

            <div class="method">

                <b>01.</b> 종양을 완전한 구형으로 가정합니다.<br>

                <b>02.</b> 산소는 표면에서 내부 방향으로
                일정한 거리 d만큼 확산한다고 가정합니다.<br>

                <b>03.</b> 산소 확산 거리는 종양 크기와
                무관하게 일정하다고 가정합니다.<br>

                <b>04.</b> 중심부 영역은 반지름 r − d인
                구로 근사합니다.

            </div>

            <br>

            <div class="panel-label">
                INTERPRETATION BOUNDARY
            </div>

            <div class="method">

                이 모델은 실제 산소 농도, 혈관 분포,
                세포의 산소 소비율 또는 괴사 여부를
                직접 계산하지 않습니다.

                따라서 계산된 중심부는
                <b>산소 공급이 제한될 가능성이 있는
                기하학적 영역</b>이며,
                실제 저산소 영역이나 괴사 영역과
                동일하다고 단정할 수 없습니다.

            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


with photo_col:

    lab_image = image_to_base64(chemist_path)

    if lab_image:

        st.markdown(
            f"""
            <img
                class="lab-photo"
                src="data:image/webp;base64,{lab_image}"
            />

            <div class="photo-caption">
                LABORATORY ENVIRONMENT /
                RESEARCH IN CONTEXT
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        """
        <div style="
            margin-top:14px;
            padding:16px 18px;
            border:1px solid rgba(169,207,222,.18);
            background:rgba(12,29,43,.65);
        ">

            <div class="panel-label">
                KEY EQUATIONS
            </div>

            <div style="color:#dff1f5;font-size:15px;margin:7px 0">
                S / V = 3 / r
            </div>

            <div style="color:#dff1f5;font-size:15px;margin:7px 0">
                f = ((r − d) / r)³ × 100
            </div>

            <div style="
                color:#819aaa;
                font-size:10px;
                margin-top:12px;
            ">
                FOR r > d; OTHERWISE f = 0
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# 12. FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">

        <span>
            TUMOR LAB — GEOMETRIC MODELING
        </span>

        <span>
            EDUCATIONAL SIMULATION ·
            NOT A CLINICAL PREDICTION TOOL
        </span>

    </div>
    """,
    unsafe_allow_html=True
)
