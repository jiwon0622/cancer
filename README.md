# cancer


# Tumor Growth Simulator

구형 종양 모델을 기반으로 종양의 크기 변화에 따른
표면적/부피 비율과 중심부 저산소 영역의 부피 비율을
계산하고 시각화하는 Streamlit 웹 애플리케이션입니다.

## 1. Mathematical Models

### Model 1. Surface Area to Volume Ratio

S/V = 3/r

### Model 2. Core Volume Fraction

Core Fraction = ((r-d)/r)^3 × 100

단, r <= d인 경우 중심부 비율은 0%로 계산합니다.

## 2. Features

- 산소 확산 거리 사용자 설정
- 종양 반지름 범위 설정
- 표면적/부피 비율 계산
- 중심부 부피 비율 계산
- 중심부 비율 50% 도달 반지름 계산
- 실시간 그래프 시각화
- PNG 및 CSV 파일 다운로드

## 3. Installation

pip install -r requirements.txt

## 4. Run

streamlit run app.py

## 5. Model Assumptions

- 종양을 구형으로 가정
- 산소 확산 거리를 일정한 값으로 가정
- 중심부 영역을 기하학적으로 계산

이 모델은 실제 종양의 산소 농도를 직접 예측하는
생리학적 모델이 아닌 단순화된 기하학적 모델입니다.
