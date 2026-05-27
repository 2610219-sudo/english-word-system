import streamlit as st
import random

# 1. 고난도 단어 데이터
단어장 = {
    "inevitable": "피할 수 없는", "ambiguous": "모호한", "comprehensive": "종합적인",
    "subtle": "미묘한", "prevalent": "널리 퍼진", "vulnerable": "취약한",
    "obsolete": "구식의", "spontaneous": "자발적인", "plausible": "그럴듯한",
    "arbitrary": "임의의", "paradox": "역설", "adversary": "상대방"
}

# 웹페이지 기본 설정 (상단 타이틀, 아이콘)
st.set_page_config(page_title="고난도 영단어 퀴즈", page_icon="📝", layout="centered")

# CSS 스타일 적용 (카드 레이아웃 및 깔끔한 UI 디자인)
st.markdown("""
    <style>
    .block-container { padding-top: 2rem; max-width: 500px; }
    .quiz-card {
        background-color: white;
        padding: 30px;
        border-radius: 20px;
        border: 4px solid #3498db;
        text-align: center;
        box-shadow: 0 10px 20px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .progress-text { font-size: 14px; color: #95a5a6; margin-bottom: 10px; }
    .word-text { font-size: 42px; color: #2c3e50; font-weight: bold; margin-bottom: 20px; }
    .success-msg { color: #2ecc71; font-weight: bold; font-size: 16px; margin-bottom: 15px; }
    .error-msg { color: #e74c3c; font-weight: bold; font-size: 16px; margin-bottom: 15px; }
    </style>
""", unsafe_transform_html=True)

# 세션 상태(Session State) 초기화 (웹페이지가 새로고침되어도 데이터 유지)
if "문제들" not in st.session_state:
    문제들 = list(단어장.keys())
    random.shuffle(문제들)
    st.session_state.문제들 = 문제들
    st.session_state.index = 0
    st.session_state.오답들 = []
    st.session_state.결과 = ""
    st.session_state.이전정답 = ""

def 입력_제출():
    # 사용자가 입력한 값 가져오기 및 공백 제거
    답 = st.session_state.user_input.strip()
    if not 답:
        return
        
    현재단어 = st.session_state.문제들[st.session_state.index]
    정답 = 단어장[현재단어]
    
    # 채점 (입력한 단어가 정답에 포함되거나 정답이 입력값에 포함되면 정답 처리)
    if 답 in 정답 or 정답 in 답:
        st.session_state.결과 = "정답"
    else:
        st.session_state.결과 = "오답"
        st.session_state.오답들.append(현재단어)
        
    st.session_state.이전정답 = 정답
    st.session_state.index += 1
    st.session_state.user_input = "" # 입력창 비우기

def 다시_시작():
    문제들 = list(단어장.keys())
    random.shuffle(문제들)
    st.session_state.문제들 = 문제들
    st.session_state.index = 0
    st.session_state.오답들 = []
    st.session_state.결과 = ""
    st.session_state.이전정답 = ""

# --- 화면 렌더링 시작 ---

# 퀴즈 진행 중일 때
if st.session_state.index < len(st.session_state.문제들):
    단어 = st.session_state.문제들[st.session_state.index]
    총문제수 = len(st.session_state.문제들)
    현재번호 = st.session_state.index + 1
    
    # 상단 퀴즈 카드 디자인 구상
    st.markdown(f"""
        <div class="quiz-card">
            <div class="progress-text">PROGRESS: {현재번호}/{총문제수}</div>
            <div class="word-text">{단어}</div>
        </div>
    """, unsafe_transform_html=True)
    
    # 이전 문제의 결과 피드백 메시지 출력
    if st.session_state.결과 == "정답":
        st.markdown(f'<div class="success-msg">✅ 정답입니다! (뜻: {st.session_state.이전정답})</div>', unsafe_transform_html=True)
    elif st.session_state.결과 == "오답":
        st.markdown(f'<div class="error-msg">❌ 오답 (이전 정답: {st.session_state.이전정답})</div>', unsafe_transform_html=True)
        
    # 뜻 입력창 (엔터를 치면 입력_제출 함수가 실행됨)
    st.text_input("뜻을 입력하세요", key="user_input", on_change=입력_제출, placeholder="여기에 정답을 적고 Enter를 누르세요.")
    
    # 확인 버튼
    st.button("확인 (Enter)", on_click=입력_제출, type="primary", use_container_width=True)

# 모든 문제를 다 풀었을 때 (종료 화면)
else:
    st.markdown("""
        <div style="text-align:center; padding:30px 0;">
            <h1 style="font-size: 50px;">🏆</h1>
            <h2>학습 완료!</h2>
        </div>
    """, unsafe_transform_html=True)
    
    unique_오답 = list(set(st.session_state.오답들))
    if unique_오답:
        st.error(f"❌ **틀린 단어 목록:** {', '.join(unique_오답)}")
    else:
        st.success("🎉 모든 문제를 맞췄습니다! 완벽합니다!")
        
    st.button("다시 시작하기", on_click=다시_시작, use_container_width=True)
