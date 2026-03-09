import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="전북 HRI v2.0 (상당온위 포함)", layout="wide")

st.title("🌧️ 전북지역 극한호우 예측 시스템 v2.0")
st.write("상당온위(Theta-e) 변수가 추가된 고도화 모델입니다.")

# --- 사이드바 입력창 ---
st.sidebar.header("📊 관측 데이터 입력")
sst = st.sidebar.slider("해수면 온도 (SST, °C)", 20.0, 32.0, 27.0)
pwat = st.sidebar.slider("가용가강수량 (PWAT, mm)", 30.0, 90.0, 75.0)
v850 = st.sidebar.slider("하층제트 속도 (V850, m/s)", 0.0, 40.0, 28.0)
theta_e = st.sidebar.slider("850hPa 상당온위 (Theta-e, K)", 310, 360, 345)

# --- HRI v2.0 계산 로직 ---
# 각 변수별 정규화 (최대/최소 기준 점수화)
s_sst = (sst - 20) / (32 - 20) * 100
s_pwat = (pwat - 30) / (90 - 30) * 100
s_v850 = (v850 - 0) / (40 - 0) * 100
s_theta = (theta_e - 310) / (360 - 310) * 100

# 가중치 부여 (상당온위와 하층제트에 높은 비중)
hri_v2 = (0.2 * s_sst) + (0.3 * s_pwat) + (0.2 * s_v850) + (0.3 * s_theta)

# --- 결과 시각화 ---
col1, col2 = st.columns([1, 1.5])

with col1:
    st.metric(label="최종 HRI v2.0 지수", value=f"{hri_v2:.1f}")
    if hri_v2 >= 80:
        st.error("🚨 [위험] 극한호우 발생 가능성 매우 높음")
    elif hri_v2 >= 60:
        st.warning("⚠️ [경계] 집중호우 대비 필요")
    else:
        st.success("✅ [안전] 기상 상황 양호")

with col2:
    # 변수별 기여도 레이더 차트 (거미줄 그래프)
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
          r=[s_sst, s_pwat, s_v850, s_theta],
          theta=['SST','PWAT','V850','Theta-e'],
          fill='toself',
          name='변수별 기여도'
    ))
    fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])), showlegend=False)
    st.plotly_chart(fig)
