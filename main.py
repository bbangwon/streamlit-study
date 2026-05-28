import datetime

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from PIL import Image

# Streamlit 앱의 제목과 설명을 작성합니다.
st.header("이것은 헤더입니다.")

# 마크다운을 사용하여 텍스트를 작성합니다.
st.markdown("1. 리스트 아이템 1\n2. 리스트 아이템 2")
st.markdown("하이퍼링크 [Google](https://www.google.com)")
st.markdown(
    """
    test :red[Red,] :green[Green,] :blue[Blue]
    bold **Bold** and italic *Italic* text.
    """
)

# st.write는 다양한 데이터 타입을 지원합니다.
st.write("이것은 write로 작성된 텍스트입니다.")

df = pd.DataFrame({"column 1": [1, 2, 3], "column 2": [4, 5, 6]})
st.write(df)

# 사용자 입력 받기
email = st.text_input("이메일을 입력하세요.", "example@example.com")
st.write(f"입력된 이메일: {email}")

# 슬라이더로 숫자 입력 받기
value = st.slider("값을 선택하세요.", 0, 100, 50)
st.write(f"선택된 값: {value}")

range_values = st.slider("범위를 선택하세요.", 0, 100, (25, 75))
st.write(f"선택된 범위: {range_values}")

# 날짜 범위 선택
start_date, end_date = st.slider(
    "날짜 범위를 선택하세요.",
    min_value=datetime.date(2020, 1, 1),
    max_value=datetime.date(2024, 12, 31),
    value=(datetime.date(2021, 1, 1), datetime.date(2021, 12, 31)),
)
st.write(f"선택된 날짜 범위: {start_date} ~ {end_date}")

# 버튼 클릭 이벤트 처리
if st.button("버튼을 클릭하세요."):
    st.write("버튼이 클릭되었습니다!")
else:
    st.write("버튼이 클릭되지 않았습니다.")

# 체크박스 입력 받기
agree = st.checkbox("동의하시나요?")

if agree:
    st.write("동의하셨습니다.")
else:
    st.write("동의하지 않으셨습니다.")

# 셀렉트 박스 입력 받기
options = ["옵션 1", "옵션 2", "옵션 3"]
selected_option = st.selectbox("옵션을 선택하세요.", options)
st.write(f"선택된 옵션: {selected_option}")

# 중첩된 셀렉트 박스 예시
country = st.selectbox("국가를 선택하세요.", ["한국", "미국", "일본"])
if country == "한국":
    city = st.selectbox("도시를 선택하세요.", ["서울", "부산", "대구"])
elif country == "미국":
    city = st.selectbox("도시를 선택하세요.", ["뉴욕", "로스앤젤레스", "시카고"])
elif country == "일본":
    city = st.selectbox("도시를 선택하세요.", ["도쿄", "오사카", "교토"])
st.write(f"선택된 국가: {country}, 선택된 도시: {city}")


# 파일 업로드 기능을 사용하여 이미지를 업로드하고 표시합니다.
uploaded_file = st.file_uploader("이미지 파일을 업로드해주세요", type=["jpg", "png"])
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="업로드된 이미지")

# 간단한 선 그래프를 그립니다.
x = np.linspace(0, 10, 30)
y = np.sin(x)

fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, y)
st.pyplot(fig)

# Plotly Express를 사용하여 산점도를 그립니다.
df = px.data.iris()

fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")
st.plotly_chart(fig)
