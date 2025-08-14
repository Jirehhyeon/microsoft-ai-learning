"""
Microsoft AI Learning - AI 채팅 애플리케이션
Streamlit을 활용한 대화형 AI 챗봇 구현
"""

import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI
from datetime import datetime
import json
from typing import List, Dict

# 환경 변수 로드
load_dotenv()

# 페이지 설정
st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖",
    layout="wide"
)

class AIAssistant:
    """AI 어시스턴트 클래스"""
    
    def __init__(self):
        """OpenAI 클라이언트 초기화"""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-3.5-turbo"
        
    def get_response(self, messages: List[Dict], temperature: float = 0.7) -> str:
        """AI 응답 생성"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"오류가 발생했습니다: {str(e)}"


def initialize_session_state():
    """세션 상태 초기화"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "assistant" not in st.session_state:
        st.session_state.assistant = AIAssistant()
    
    if "chat_mode" not in st.session_state:
        st.session_state.chat_mode = "일반 대화"
    
    if "temperature" not in st.session_state:
        st.session_state.temperature = 0.7


def save_chat_history():
    """채팅 기록 저장"""
    if st.session_state.messages:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"chat_history_{timestamp}.json"
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(st.session_state.messages, f, ensure_ascii=False, indent=2)
        
        return filename
    return None


def main():
    """메인 애플리케이션"""
    
    # 세션 상태 초기화
    initialize_session_state()
    
    # 헤더
    st.title("🤖 AI Chat Assistant")
    st.markdown("Microsoft AI Learning Project - 대화형 AI 챗봇")
    
    # 사이드바 설정
    with st.sidebar:
        st.header("⚙️ 설정")
        
        # 채팅 모드 선택
        chat_modes = {
            "일반 대화": "친근한 AI 어시스턴트",
            "코딩 도우미": "프로그래밍 전문가",
            "창의적 글쓰기": "창의적인 작가",
            "학습 멘토": "교육 전문가",
            "비즈니스 컨설턴트": "비즈니스 전략가"
        }
        
        selected_mode = st.selectbox(
            "채팅 모드",
            options=list(chat_modes.keys()),
            index=list(chat_modes.keys()).index(st.session_state.chat_mode)
        )
        
        if selected_mode != st.session_state.chat_mode:
            st.session_state.chat_mode = selected_mode
            st.session_state.messages = []
        
        st.caption(f"역할: {chat_modes[selected_mode]}")
        
        # Temperature 설정
        st.session_state.temperature = st.slider(
            "창의성 레벨 (Temperature)",
            min_value=0.0,
            max_value=1.0,
            value=st.session_state.temperature,
            step=0.1,
            help="낮을수록 일관된 답변, 높을수록 창의적인 답변"
        )
        
        st.divider()
        
        # 채팅 기록 관리
        st.header("📝 채팅 기록")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("💾 저장", use_container_width=True):
                filename = save_chat_history()
                if filename:
                    st.success(f"저장됨: {filename}")
        
        with col2:
            if st.button("🗑️ 초기화", use_container_width=True):
                st.session_state.messages = []
                st.rerun()
        
        # 통계
        st.divider()
        st.header("📊 통계")
        st.metric("총 메시지", len(st.session_state.messages))
        
        user_messages = len([m for m in st.session_state.messages if m["role"] == "user"])
        assistant_messages = len([m for m in st.session_state.messages if m["role"] == "assistant"])
        
        st.metric("사용자 메시지", user_messages)
        st.metric("AI 응답", assistant_messages)
    
    # 메인 채팅 영역
    chat_container = st.container()
    
    with chat_container:
        # 채팅 기록 표시
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    # 입력 영역
    if prompt := st.chat_input("메시지를 입력하세요..."):
        # 사용자 메시지 추가
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # 사용자 메시지 표시
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # AI 응답 생성
        with st.chat_message("assistant"):
            with st.spinner("생각 중..."):
                # 시스템 프롬프트 구성
                system_prompt = {
                    "일반 대화": "당신은 친근하고 도움이 되는 AI 어시스턴트입니다.",
                    "코딩 도우미": "당신은 경험 많은 프로그래머입니다. 코드 예제와 함께 명확한 설명을 제공합니다.",
                    "창의적 글쓰기": "당신은 창의적이고 상상력이 풍부한 작가입니다.",
                    "학습 멘토": "당신은 인내심 있고 격려하는 교육자입니다. 복잡한 개념을 쉽게 설명합니다.",
                    "비즈니스 컨설턴트": "당신은 전략적 사고를 가진 비즈니스 전문가입니다."
                }
                
                # 메시지 구성
                messages = [
                    {"role": "system", "content": system_prompt[st.session_state.chat_mode]}
                ] + st.session_state.messages
                
                # AI 응답 받기
                response = st.session_state.assistant.get_response(
                    messages,
                    temperature=st.session_state.temperature
                )
                
                # 응답 표시
                st.markdown(response)
                
                # 응답 저장
                st.session_state.messages.append({"role": "assistant", "content": response})
    
    # 푸터
    st.divider()
    st.caption("🎓 Microsoft Generative AI for Beginners 학습 프로젝트")
    st.caption("⚡ Powered by OpenAI GPT-3.5")


def run_streamlit():
    """Streamlit 앱 실행"""
    if not os.getenv("OPENAI_API_KEY"):
        st.error("⚠️ OPENAI_API_KEY 환경 변수를 설정해주세요!")
        st.info("""
        설정 방법:
        1. `.env` 파일 생성
        2. `OPENAI_API_KEY=your-api-key-here` 추가
        3. 앱 재시작
        """)
        st.stop()
    
    main()


if __name__ == "__main__":
    run_streamlit()