import streamlit as st

# 사이드바에 사용자 입력을 받는 예시입니다.
user_name = st.sidebar.text_input("이름을 입력하세요.")
user_age = st.sidebar.slider("나이를 선택하세요.", 0, 100, 25)
submit_button = st.sidebar.button("제출")

if submit_button:
    st.write(f"이름: {user_name}")
    st.write(f"나이: {user_age}")

# 레이아웃을 사용하여 콘텐츠를 정렬하는 예시입니다.
col1, col2 = st.columns(2)

with col1:
    st.header("첫 번째 열")
    st.write("이것은 첫 번째 열입니다.")

with col2:
    st.header("두 번째 열")
    st.write("이것은 두 번째 열입니다.")


tab1, tab2 = st.tabs(["탭 1", "탭 2"])

with tab1:
    st.header("탭 1")
    st.write("이것은 탭 1의 내용입니다.")

with tab2:
    st.header("탭 2")
    st.write("이것은 탭 2의 내용입니다.")
