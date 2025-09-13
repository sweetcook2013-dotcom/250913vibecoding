import streamlit as st
import random
import time

# 페이지 기본 설정
st.set_page_config(
    page_title="MBTI 사회생활 마법서 ✨",
    page_icon="🧭",
    layout="centered"
)

# 헤더
st.title("🧭 MBTI별 '사회생활 마법서'")
st.markdown("당신의 MBTI를 고르면 ✨마법같은 사회생활 꿀팁✨을 전해드릴게요! 😎💌")

# 선택박스
MBTI_OPTIONS = [
    "ISTJ","ISFJ","INFJ","INTJ",
    "ISTP","ISFP","INFP","INTP",
    "ESTP","ESFP","ENFP","ENTP",
    "ESTJ","ESFJ","ENFJ","ENTJ"
]

MBTI_TIPS = {
    "ENFP": [
        "🌈 다양한 사람과 네트워킹하며 영감을 나눠요!",
        "💬 호기심 가득한 질문으로 분위기를 UP!",
        "📅 일정 관리 앱으로 아이디어를 현실로 만들어봐요!",
        "🧘 잠깐 멈추고 우선순위를 정리하면 마법처럼 효율↑",
    ],
    "ISTJ": [
        "📋 업무 리스트를 꼼꼼히 작성해두면 모두 안심해요!",
        "🔑 약속 시간은 반드시 지켜 신뢰도 UP ⏰",
        "📣 회의에서는 핵심만 간결하게 전달해요!",
        "🧭 규칙과 절차를 존중하면 갈등이 줄어요!",
    ],
    "INFP": [
        "💖 진심 어린 공감과 배려로 신뢰를 쌓아요!",
        "📚 가치를 나누면 사람들과 깊게 연결돼요!",
        "📝 생각을 글이나 그림으로 표현해 보세요!",
        "🧘 자기 돌봄 시간을 꼭 챙기세요 🌿",
    ],
    # 필요하면 다른 유형도 여기에 추가 가능
}

# 사이드바 꾸미기
with st.sidebar:
    st.markdown("## 🪄 마법 설정")
    st.info("선택한 MBTI에 맞는 사회생활 마법 팁을 볼 수 있어요 ✨")
    if st.button("🎲 랜덤 MBTI 뽑기"):
        random_type = random.choice(MBTI_OPTIONS)
        st.session_state["selected_mbti"] = random_type
    selected_mbti = st._
