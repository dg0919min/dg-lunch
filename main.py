
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="당곡고등학교 급식실",
    page_icon="😆",
    layout="centered"
)

# 앱 제목
st.title("당곡고등학교 급식실")
st.subheader("12월 3일(목) 점심 메뉴")
st.write("오늘의 급식 메뉴에 하트와 깨진 하트를 눌러 주세요!")

# 메뉴 이름과 그림 주소를 함께 저장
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

# 처음 실행할 때 메뉴별 좋아요와 싫어요 수를 0으로 설정
if "hearts" not in st.session_state:
    st.session_state.hearts = [0] * len(menus)

if "broken_hearts" not in st.session_state:
    st.session_state.broken_hearts = [0] * len(menus)

# 메뉴를 한 줄씩 화면에 표시하기
for i, menu in enumerate(menus):

    # 그림, 메뉴 이름, 좋아요, 싫어요 버튼을 배치할 공간 만들기
    col1, col2, col3, col4 = st.columns([1, 4, 1, 1])

    # 메뉴 그림 표시
    with col1:
        st.image(
            menu["image"],
            width=70
        )

    # 메뉴 이름 표시
    with col2:
        st.write(menu["name"])

    # 좋아요 버튼 표시
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[i]}",
            key=f"heart_{i}"
        ):
            # 해당 메뉴의 좋아요 수를 1 증가
            st.session_state.hearts[i] += 1

            # 변경된 하트 수를 화면에 반영
            st.rerun()

    # 싫어요 버튼 표시
    with col4:
        if st.button(
            f"💔 {st.session_state.broken_hearts[i]}",
            key=f"broken_heart_{i}"
        ):
            # 해당 메뉴의 싫어요 수를 1 증가
            st.session_state.broken_hearts[i] += 1

            # 변경된 깨진 하트 수를 화면에 반영
            st.rerun()
