
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 계절별 배경색 설정
seasons = {
    "봄 🌸": {
        "background": "#FFF0F5",
        "header": "#F8C8DC",
        "text": "#7A3E65"
    },
    "여름 🌊": {
        "background": "#E8F8FF",
        "header": "#A7DFF5",
        "text": "#174A68"
    },
    "가을 🍁": {
        "background": "#FFF1E0",
        "header": "#E9B980",
        "text": "#7A4525"
    },
    "겨울 ❄️": {
        "background": "#EEF2FF",
        "header": "#C8D7F5",
        "text": "#30466D"
    }
}

# 계절 선택 메뉴
st.sidebar.title("배경 선택")
season = st.sidebar.selectbox(
    "원하는 계절을 선택하세요.",
    list(seasons.keys())
)

# 선택한 계절의 색상 가져오기
colors = seasons[season]

# 선택한 계절에 맞게 배경과 글자 색상 변경
st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {colors["background"]};
    }}

    h1, h2, h3, p, label {{
        color: {colors["text"]};
    }}

    .season-header {{
        background-color: {colors["header"]};
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 20px;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# 앱 제목
st.markdown(
    f"""
    <div class="season-header">
        <h1>💗 두근두근 급식실</h1>
        <h3>12월 3일(목) 점심 메뉴</h3>
        <p>{season} 배경</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("오늘의 급식 메뉴에 하트와 깨진 하트를 눌러 주세요!")

# 메뉴 이름과 그림 주소
menus = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# 처음 실행할 때 좋아요와 싫어요 수를 0으로 설정
if "hearts" not in st.session_state:
    st.session_state.hearts = [0] * len(menus)

if "broken_hearts" not in st.session_state:
    st.session_state.broken_hearts = [0] * len(menus)

# 메뉴를 한 줄씩 화면에 표시하기
for i, menu in enumerate(menus):

    # 그림, 메뉴 이름, 좋아요, 싫어요 버튼 배치
    col1, col2, col3, col4 = st.columns([1, 4, 1, 1])

    # 메뉴 그림
    with col1:
        st.image(menu["image"], width=70)

    # 메뉴 이름
    with col2:
        st.write(menu["name"])

    # 좋아요 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[i]}",
            key=f"heart_{i}"
        ):
            st.session_state.hearts[i] += 1
            st.rerun()

    # 싫어요 버튼
    with col4:
        if st.button(
            f"💔 {st.session_state.broken_hearts[i]}",
            key=f"broken_heart_{i}"
        ):
            st.session_state.broken_hearts[i] += 1
            st.rerun()
