"""
종양 크기와 저산소 영역: 기하학 모델 (구 가정)

[모델 1] 표면적/부피 비  S/V = 4πr² / (4/3 πr³) = 3/r
[모델 2] 표면에서 거리 d 이상 떨어진 '중심부 비율' = ((r - d) / r)^3   (r > d 일 때)

※ d (산소가 닿는 거리)는 아래 DIFFUSION_D_UM 값을 '논문에서 확인한 값'으로 바꿔서 쓸 것!
   지금 값(150)은 예시용 가정값이야.

필요한 패키지: numpy, matplotlib
    pip install numpy matplotlib
한글 폰트가 깨지면:  pip install koreanize-matplotlib
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

# ---------------------------------------------------------------
# 0. 설정 (여기만 바꾸면 돼)
# ---------------------------------------------------------------
DIFFUSION_D_UM = 150          # 산소 확산 거리 d (μm)  ← 논문 값으로 교체!
R_MIN_UM, R_MAX_UM = 10, 1000  # 종양 반지름 범위 (μm)
SAVE_NAME = "tumor_sv_model.png"

# ---------------------------------------------------------------
# 1. 한글 폰트 설정 (OS별 자동 탐색)
# ---------------------------------------------------------------
try:
    import koreanize_matplotlib  # noqa: F401  (설치되어 있으면 자동 적용)
except ImportError:
    candidates = ["Malgun Gothic", "AppleGothic", "NanumGothic",
                  "Noto Sans CJK KR", "Noto Sans KR"]
    installed = {f.name for f in font_manager.fontManager.ttflist}
    for name in candidates:
        if name in installed:
            plt.rcParams["font.family"] = name
            break
plt.rcParams["axes.unicode_minus"] = False

# ---------------------------------------------------------------
# 2. 계산
# ---------------------------------------------------------------
r = np.linspace(R_MIN_UM, R_MAX_UM, 500)          # 반지름 (μm)

surface_area = 4 * np.pi * r**2                   # 표면적
volume = (4 / 3) * np.pi * r**3                   # 부피
sv_ratio = surface_area / volume                  # S/V (= 3/r)

# 표면에서 d 이상 떨어진 중심부(산소가 부족해지는 영역)의 부피 비율
core_r = np.clip(r - DIFFUSION_D_UM, 0, None)
core_fraction = (core_r / r) ** 3 * 100           # %

# 검산: 수치 계산한 S/V가 3/r과 같은지 확인
assert np.allclose(sv_ratio, 3 / r), "S/V 계산이 3/r과 일치하지 않아요!"

# 중심부가 생기기 시작하는 반지름 = d,  중심부가 절반을 넘는 반지름
r_half = DIFFUSION_D_UM / (1 - 0.5 ** (1 / 3))
print(f"[결과] r = d = {DIFFUSION_D_UM} μm 이하에서는 중심부 저산소 영역이 없음")
print(f"[결과] 중심부가 부피의 50%가 되는 반지름 ≈ {r_half:.0f} μm")
for rr in (100, 200, 500, 1000):
    cf = (max(rr - DIFFUSION_D_UM, 0) / rr) ** 3 * 100
    print(f"        r = {rr:>4} μm → S/V = {3 / rr:.4f} /μm, 중심부 비율 = {cf:5.1f} %")

# ---------------------------------------------------------------
# 3. 그래프
# ---------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))

# (a) S/V = 3/r
ax = axes[0]
ax.plot(r, sv_ratio, color="#1f6feb", lw=2.4)
ax.set_title("(a) 반지름이 커질수록 표면적/부피 비는 감소", fontsize=12)
ax.set_xlabel("종양 반지름 r (μm)")
ax.set_ylabel("표면적 ÷ 부피 (1/μm)")
ax.text(0.55, 0.78, r"$\frac{S}{V}=\frac{4\pi r^{2}}{\frac{4}{3}\pi r^{3}}=\frac{3}{r}$",
        transform=ax.transAxes, fontsize=15)
ax.grid(alpha=0.3)

# (b) 중심부 비율
ax = axes[1]
ax.plot(r, core_fraction, color="#d1242f", lw=2.4)
ax.axvline(DIFFUSION_D_UM, color="gray", ls="--", lw=1)
ax.text(DIFFUSION_D_UM - 15, 50, f"r = d = {DIFFUSION_D_UM} μm\n(가정값)", fontsize=9,
        color="gray", ha="right")
ax.set_title("(b) 산소가 닿기 어려운 중심부의 비율", fontsize=12)
ax.set_xlabel("종양 반지름 r (μm)")
ax.set_ylabel("중심부 부피 비율 (%)")
ax.text(0.40, 0.18, r"$\left(\frac{r-d}{r}\right)^{3}\times 100$",
        transform=ax.transAxes, fontsize=14)
ax.set_ylim(0, 100)
ax.grid(alpha=0.3)

fig.suptitle("구형 종양 모델: 크기가 커질수록 저산소 영역이 생긴다", fontsize=13, y=1.02)
fig.tight_layout()
fig.savefig(SAVE_NAME, dpi=200, bbox_inches="tight")
print(f"[저장] {SAVE_NAME}")
plt.show()
