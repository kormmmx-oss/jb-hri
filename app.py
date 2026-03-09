import streamlit as st
import pandas as pd

# 제목과 설명
st.title("🌧️ 전북 극한호우 HRI 계산기")
st.write("슬라이더를 조절하여 실시간 위험도를 시뮬레이션 하세요.")

# 변수 입력 (슬라이더)
sst = st.slider("서해 해수면 온도 (SST, °C)", 20.0, 32.0, 26.0)
pwat = st.slider("가용가강수량 (PWAT, mm)", 30.0, 90.0, 70.0)
v850 = st.slider("하층제트 속도 (V850, m/s)", 0.0, 40.0, 25.0)
cape = st.slider("대류불안정 (CAPE, J/kg)", 0, 4000, 2000)

# HRI 계산 (가중치 각 25%)
hri = ( (sst-20)/12 + (pwat-30)/60 + v850/40 + cape/4000 ) / 4 * 100

# 결과 출력
st.divider()
st.subheader(f"현재 HRI 지수: {hri:.1f}점")

if hri >= 80:
    st.error("🚨 [극한호우] 즉시 대피 및 대응 단계입니다!")
elif hri >= 60:
    st.warning("⚠️ [집중호우] 주의가 필요합니다.")
else:
    st.success("✅ [보통] 현재 안전한 상태입니다.")