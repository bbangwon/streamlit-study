# Streamlit Study

Streamlit으로 간단한 대시보드/프로토타입을 연습하기 위한 예제 레포입니다. 학습용으로 빠르게 기능을 시도하고 UI를 만들어보는 용도로 설계했습니다.

**요구사항**
- Python 3.8 이상
- `streamlit` (권장: `pandas`, `matplotlib`)

설치
```bash
python -m pip install --upgrade pip
pip install streamlit pandas matplotlib
```

실행
```bash
streamlit run main.py
```

예제 개요
- `main.py`에 포함된 기본 예제는 다음을 보여줍니다:
  - 사용자 입력(슬라이더, 체크박스)
  - `pandas` 데이터프레임 출력
  - 라인 차트 시각화

빠른 예제 코드 (`main.py`에 붙여넣기 가능)
```python
import streamlit as st
import pandas as pd
import numpy as np

st.title("Streamlit 연습 예제")

n = st.slider("샘플 수 선택", 10, 1000, 100)
data = pd.DataFrame({
    "x": np.linspace(0, 10, n),
    "y": np.sin(np.linspace(0, 10, n)) + np.random.normal(0, 0.2, n)
})

st.write("샘플 데이터 (상위 5개)", data.head())
st.line_chart(data.set_index("x")["y"])

if st.checkbox("데이터 통계 보기"):
    st.write(data.describe())
```

파일 구조
- `main.py` — 실행용 Streamlit 앱
- `README.md` — 프로젝트 설명(이 파일)
- `pyproject.toml` — 프로젝트 메타정보(선택)

확장 아이디어
- 사용자 폼(`st.form`)과 입력 검증 추가
- CSV 업로드 및 동적 시각화 기능 추가
- `st.cache_data` / `st.cache_resource`로 데이터 캐싱 실습

참고 및 라이선스
- 학습용 샘플이므로 필요에 따라 MIT 등 적절한 라이선스를 추가하세요.

문의
- 변경이나 추가 아이디어가 있으면 알려주세요.
