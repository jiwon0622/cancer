
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
import io

# --------------------------------------------------
# 0. 페이지 설정
# --------------------------------------------------
st.set_page_config(
    page_title="Tumor Growth Simulator",
    page_icon="🔬",
    layout="wide"
)

# --------------------------------------------------
# 1. 한글 폰트 설정
# --------------------------------------------------
try:
    import koreanize_matplotlib
except ImportError:
    candidates = [
        "Malgun Gothic",
        "AppleGothic",
        "NanumGothic",
        "Noto Sans CJK KR",
        "Noto Sans KR"
    ]

    installed = {
        f.name for f in font_manager.fontManager.ttflist
    }

    for name in candidates:
        if name in installed:
            plt.rcParams["font.family"] = name
            break

plt.rcParams["axes.unicode_minus"] = False

# --------------------------------------------------
# 2. 웹사이트 제목 및 설명
# --------------------------------------------------
st.title("🔬 Tumor Growth Simulator")

st.markdown("""
### 구형 종양 모델을 이용한 산소 확산과 저산소 영역 분석

종양의 크기가 증가함에 따라 표면적/부피 비율이
어떻게 변화하고, 산소 공급이 제한되는 중심부의
부피 비율이 어떻게 증가하는지 수학적으로 분석합니다.
""")

st.divider()

# --------------------------------------------------
# 3. 사용자 설정
# --------------------------------------------------
st.sidebar.header("⚙️ 시뮬레이션 설정")

st.sidebar.markdown("**산소 확산 거리 (d)**")

diffusion_d = st.sidebar.number_input(
    "산소 확산 거리 (μm)",
    min_value=1,
    max_value=2000,
    value=150,
    step=10,
    help="현재 150 μm는 예시용 가정값입니다."
)

st.sidebar.caption(
    "실제 연구에 사용할 경우 논문에서 확인한 "
    "조건에 맞는 값으로 변경하세요."
)

st.sidebar.divider()

st.sidebar.markdown("**종양 반지름 범위**")

r_min = st.sidebar.number_input(
    "최소 반지름 (μm)",
    min_value=1,
    max_value=10000,
    value=10
)

r_max = st.sidebar.number_input(
    "최대 반지름 (μm)",
    min_value=2,
    max_value=10000,
    value=1000
)

if r_min >= r_max:
    st.error("최대 반지름은 최소 반지름보다 커야 합니다.")
    st.stop()

# --------------------------------------------------
# 4. 수학적 계산
# --------------------------------------------------
r = np.linspace(r_min, r_max, 500)

# 구의 표면적과 부피
surface_area = 4 * np.pi * r**2
volume = (4 / 3) * np.pi * r**3

# 표면적 / 부피 비율
sv_ratio = surface_area / volume

# 중심부 반지름
core_r = np.clip(r - diffusion_d, 0, None)

# 중심부 부피 비율 (%)
core_fraction = (core_r / r)**3 * 100

# 계산 검증
assert np.allclose(sv_ratio, 3 / r)

# 중심부 비율이 50%가 되는 반지름
r_half = diffusion_d / (1 - 0.5**(1 / 3))

# --------------------------------------------------
# 5. 핵심 결과 출력
# --------------------------------------------------
st.subheader("📊 시뮬레이션 결과")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "산소 확산 거리",
        f"{diffusion_d:,} μm"
    )

with col2:
    st.metric(
        "중심부 50% 도달 반지름",
        f"{r_half:,.1f} μm"
    )

with col3:
    st.metric(
        "최대 반지름",
        f"{r_max:,} μm"
    )

st.info(
    f"반지름이 {diffusion_d:,} μm 이하일 때는 "
    "이 모델에서 중심부 영역의 부피 비율이 0%입니다."
)

# --------------------------------------------------
# 6. 개별 반지름 계산 결과
# --------------------------------------------------
st.subheader("📋 주요 반지름별 계산 결과")

sample_r = [100, 200, 500, 1000]

result_data = []

for rr in sample_r:
    cf = (max(rr - diffusion_d, 0) / rr)**3 * 100

    result_data.append({
        "반지름 (μm)": rr,
        "S/V (1/μm)": round(3 / rr, 5),
        "중심부 비율 (%)": round(cf, 2)
    })

st.dataframe(
    result_data,
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# 7. 그래프 생성
# --------------------------------------------------
st.subheader("📈 수학적 모델 시각화")

fig, axes = plt.subplots(
    1, 2,
    figsize=(13, 5)
)

# (a) 표면적 / 부피 비율
ax = axes[0]

ax.plot(
    r,
    sv_ratio,
    color="#1f6feb",
    linewidth=2.4
)

ax.set_title(
    "(a) 반지름에 따른 표면적/부피 비율"
)

ax.set_xlabel("종양 반지름 r (μm)")
ax.set_ylabel("표면적 / 부피 (1/μm)")

ax.text(
    0.52, 0.80,
    r"$S/V = 3/r$",
    transform=ax.transAxes,
    fontsize=16
)

ax.grid(alpha=0.3)

# (b) 중심부 저산소 영역 비율
ax = axes[1]

ax.plot(
    r,
    core_fraction,
    color="#d1242f",
    linewidth=2.4
)

ax.axvline(
    diffusion_d,
    color="gray",
    linestyle="--",
    linewidth=1
)

ax.text(
    0.04, 0.90,
    f"d = {diffusion_d} μm",
    transform=ax.transAxes,
    fontsize=10,
    color="gray"
)

ax.set_title(
    "(b) 중심부 영역의 부피 비율"
)

ax.set_xlabel("종양 반지름 r (μm)")
ax.set_ylabel("중심부 부피 비율 (%)")

ax.text(
    0.38, 0.18,
    r"$((r-d)/r)^3 \times 100$",
    transform=ax.transAxes,
    fontsize=14
)

ax.set_ylim(0, 100)
ax.grid(alpha=0.3)

fig.suptitle(
    "구형 종양 모델: 크기에 따른 저산소 중심부 변화",
    fontsize=14
)

fig.tight_layout()

st.pyplot(fig)

# --------------------------------------------------
# 8. 그래프 다운로드
# --------------------------------------------------
buffer = io.BytesIO()

fig.savefig(
    buffer,
    format="png",
    dpi=200,
    bbox_inches="tight"
)

buffer.seek(0)

st.download_button(
    label="📥 그래프 PNG 다운로드",
    data=buffer,
    file_name="tumor_sv_model.png",
    mime="image/png"
)

# --------------------------------------------------
# 9. 계산 데이터 CSV 다운로드
# --------------------------------------------------
csv_data = np.column_stack([
    r,
    sv_ratio,
    core_fraction
])

csv_header = (
    "Tumor_radius_um,"
    "Surface_area_volume_ratio,"
    "Core_fraction_percent"
)

csv_buffer = io.StringIO()

np.savetxt(
    csv_buffer,
    csv_data,
    delimiter=",",
    header=csv_header,
    comments="",
    fmt="%.6f"
)

st.download_button(
    label="📥 계산 데이터 CSV 다운로드",
    data=csv_buffer.getvalue(),
    file_name="tumor_simulation_data.csv",
    mime="text/csv"
)

# --------------------------------------------------
# 10. 모델의 가정 및 한계
# --------------------------------------------------
st.divider()

st.subheader("📖 모델의 수학적 가정과 한계")

st.markdown("""
1. 종양은 완전한 구형이라고 가정합니다.
2. 산소는 종양 표면에서 내부 방향으로 일정한 거리만큼
   확산할 수 있다고 가정합니다.
3. 산소 확산 거리는 종양의 크기와 관계없이 일정합니다.
4. 중심부 영역의 부피 비율을 기하학적으로 계산합니다.

**주의:** 이 모델은 실제 종양 내부의 산소 농도나
세포의 생존 여부를 직접 계산하지 않습니다.
중심부 영역을 산소 공급이 제한될 수 있는 영역으로
단순화하여 추정한 기하학적 모델입니다.
""")

st.caption(
    "Tumor Growth Simulator | Spherical Geometric Model"
)
