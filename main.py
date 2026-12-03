
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 앱 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")
st.write("오늘의 급식 메뉴에 하트를 눌러 주세요!")

# 오늘의 급식 메뉴
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 메뉴별 하트 수를 저장할 공간 만들기
# 처음 실행할 때만 각 메뉴의 하트 수를 0으로 설정
if "hearts" not in st.session_state:
    st.session_state.hearts = [0] * len(menus)

# 메뉴를 한 줄씩 화면에 표시하기
for i, menu in enumerate(menus):

    # 메뉴 이름과 하트 버튼을 같은 줄에 배치
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"🍽️ {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수가 1 증가
        if st.button(
            f"❤️ {st.session_state.hearts[i]}",
            key=f"heart_{i}"
        ):
            st.session_state.hearts[i] += 1

            # 버튼을 누른 후 화면을 다시 표시
            st.rerun()

