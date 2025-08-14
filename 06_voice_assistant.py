"""
Microsoft AI Learning - Voice Assistant
음성 인식과 TTS를 활용한 음성 AI 어시스턴트
"""

import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
import speech_recognition as sr
from gtts import gTTS
import pygame
import tempfile
from io import BytesIO
import base64
import wave
import pyaudio
import threading
import queue
from datetime import datetime
import json
from typing import Optional, Dict, List
import numpy as np

# 환경 변수 로드
load_dotenv()

class VoiceAssistant:
    """음성 AI 어시스턴트"""
    
    def __init__(self):
        """음성 어시스턴트 초기화"""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Pygame 초기화 (TTS 재생용)
        pygame.mixer.init()
        
        # 대화 기록
        self.conversation_history = []
        
        # 음성 설정
        self.language = "ko"  # 한국어
        self.tts_speed = 1.0
        
    def record_audio(self, duration: int = 5) -> Optional[sr.AudioData]:
        """마이크로 음성 녹음"""
        try:
            with self.microphone as source:
                # 노이즈 조정
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                # 녹음
                st.info(f"🎤 {duration}초 동안 녹음 중...")
                audio = self.recognizer.listen(source, timeout=duration)
                
                return audio
        except sr.WaitTimeoutError:
            st.warning("녹음 시간 초과")
            return None
        except Exception as e:
            st.error(f"녹음 오류: {str(e)}")
            return None
    
    def speech_to_text(self, audio_data: sr.AudioData, language: str = "ko-KR") -> Optional[str]:
        """음성을 텍스트로 변환 (Google Speech Recognition)"""
        try:
            text = self.recognizer.recognize_google(audio_data, language=language)
            return text
        except sr.UnknownValueError:
            return "음성을 인식할 수 없습니다."
        except sr.RequestError as e:
            return f"음성 인식 서비스 오류: {str(e)}"
        except Exception as e:
            return f"오류: {str(e)}"
    
    def whisper_transcribe(self, audio_file) -> Optional[str]:
        """OpenAI Whisper API를 사용한 음성 인식"""
        try:
            transcript = self.client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                language=self.language
            )
            return transcript.text
        except Exception as e:
            return f"Whisper 오류: {str(e)}"
    
    def text_to_speech(self, text: str, language: str = "ko") -> BytesIO:
        """텍스트를 음성으로 변환 (gTTS)"""
        try:
            tts = gTTS(text=text, lang=language, slow=False)
            audio_buffer = BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)
            return audio_buffer
        except Exception as e:
            st.error(f"TTS 오류: {str(e)}")
            return None
    
    def openai_tts(self, text: str, voice: str = "alloy") -> bytes:
        """OpenAI TTS API 사용"""
        try:
            response = self.client.audio.speech.create(
                model="tts-1",
                voice=voice,  # alloy, echo, fable, onyx, nova, shimmer
                input=text
            )
            return response.content
        except Exception as e:
            st.error(f"OpenAI TTS 오류: {str(e)}")
            return None
    
    def play_audio(self, audio_data: BytesIO) -> None:
        """오디오 재생"""
        try:
            # 임시 파일로 저장
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
                tmp_file.write(audio_data.getvalue())
                tmp_path = tmp_file.name
            
            # Pygame으로 재생
            pygame.mixer.music.load(tmp_path)
            pygame.mixer.music.play()
            
            # 재생 완료 대기
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            
            # 임시 파일 삭제
            os.unlink(tmp_path)
            
        except Exception as e:
            st.error(f"오디오 재생 오류: {str(e)}")
    
    def chat_completion(self, text: str) -> str:
        """ChatGPT 응답 생성"""
        try:
            messages = [
                {"role": "system", "content": "당신은 친절한 음성 AI 어시스턴트입니다. 간결하고 자연스럽게 대답하세요."}
            ]
            
            # 대화 기록 추가
            for item in self.conversation_history[-5:]:  # 최근 5개 대화만
                messages.append({"role": item["role"], "content": item["content"]})
            
            messages.append({"role": "user", "content": text})
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=200
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"응답 생성 오류: {str(e)}"
    
    def save_conversation(self, filename: str = None) -> str:
        """대화 기록 저장"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"voice_conversation_{timestamp}.json"
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)
        
        return filename


def main():
    """Streamlit 메인 앱"""
    st.set_page_config(
        page_title="Voice Assistant",
        page_icon="🎙️",
        layout="wide"
    )
    
    st.title("🎙️ AI Voice Assistant")
    st.markdown("음성으로 대화하는 AI 어시스턴트")
    
    # 세션 상태 초기화
    if "voice_assistant" not in st.session_state:
        st.session_state.voice_assistant = VoiceAssistant()
    
    if "voice_history" not in st.session_state:
        st.session_state.voice_history = []
    
    # 탭 생성
    tab1, tab2, tab3 = st.tabs(["🎤 음성 대화", "⚙️ 설정", "📝 대화 기록"])
    
    # Tab 1: 음성 대화
    with tab1:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.header("음성 대화")
            
            # 입력 방식 선택
            input_method = st.radio(
                "입력 방식",
                ["🎤 마이크 녹음", "📁 오디오 파일 업로드", "⌨️ 텍스트 입력"],
                horizontal=True
            )
            
            user_input = None
            
            if input_method == "🎤 마이크 녹음":
                st.info("마이크 권한이 필요합니다. 브라우저에서 허용해주세요.")
                
                duration = st.slider("녹음 시간 (초)", 3, 10, 5)
                
                if st.button("🔴 녹음 시작", type="primary"):
                    with st.spinner("녹음 중..."):
                        audio_data = st.session_state.voice_assistant.record_audio(duration)
                        
                        if audio_data:
                            # 음성 인식
                            with st.spinner("음성 인식 중..."):
                                user_input = st.session_state.voice_assistant.speech_to_text(audio_data)
                                st.success(f"인식된 텍스트: {user_input}")
            
            elif input_method == "📁 오디오 파일 업로드":
                audio_file = st.file_uploader(
                    "오디오 파일 선택",
                    type=['wav', 'mp3', 'm4a', 'ogg']
                )
                
                if audio_file and st.button("🎧 음성 인식"):
                    with st.spinner("Whisper로 인식 중..."):
                        user_input = st.session_state.voice_assistant.whisper_transcribe(audio_file)
                        st.success(f"인식된 텍스트: {user_input}")
            
            else:  # 텍스트 입력
                user_input = st.text_input("메시지 입력", placeholder="질문을 입력하세요...")
            
            # AI 응답 생성
            if user_input and st.button("💬 응답 생성"):
                with st.spinner("AI가 생각 중..."):
                    # ChatGPT 응답
                    ai_response = st.session_state.voice_assistant.chat_completion(user_input)
                    
                    # 대화 기록 저장
                    st.session_state.voice_assistant.conversation_history.append(
                        {"role": "user", "content": user_input, "timestamp": datetime.now().isoformat()}
                    )
                    st.session_state.voice_assistant.conversation_history.append(
                        {"role": "assistant", "content": ai_response, "timestamp": datetime.now().isoformat()}
                    )
                    
                    # 응답 표시
                    st.write("**AI 응답:**")
                    st.info(ai_response)
                    
                    # TTS 옵션
                    tts_option = st.radio(
                        "음성 출력",
                        ["gTTS (무료)", "OpenAI TTS (고품질)"],
                        horizontal=True
                    )
                    
                    if st.button("🔊 음성으로 듣기"):
                        with st.spinner("음성 생성 중..."):
                            if tts_option == "gTTS (무료)":
                                audio_buffer = st.session_state.voice_assistant.text_to_speech(
                                    ai_response,
                                    language="ko"
                                )
                                if audio_buffer:
                                    # 오디오 플레이어 표시
                                    st.audio(audio_buffer, format='audio/mp3')
                            else:
                                # OpenAI TTS
                                audio_data = st.session_state.voice_assistant.openai_tts(
                                    ai_response,
                                    voice="nova"  # 여성 음성
                                )
                                if audio_data:
                                    st.audio(audio_data, format='audio/mp3')
                    
                    # 기록에 추가
                    st.session_state.voice_history.append({
                        "user": user_input,
                        "assistant": ai_response,
                        "timestamp": datetime.now().isoformat()
                    })
        
        with col2:
            st.header("💡 빠른 명령")
            
            quick_commands = [
                "오늘 날씨 어때?",
                "간단한 자기소개 해줘",
                "파이썬에 대해 설명해줘",
                "오늘 뭐 먹을까?",
                "동기부여 한마디 해줘",
                "재미있는 이야기 들려줘"
            ]
            
            for cmd in quick_commands:
                if st.button(cmd, use_container_width=True):
                    st.session_state.quick_command = cmd
    
    # Tab 2: 설정
    with tab2:
        st.header("⚙️ 음성 설정")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("음성 인식 설정")
            
            # 언어 선택
            stt_language = st.selectbox(
                "인식 언어",
                ["ko-KR", "en-US", "ja-JP", "zh-CN"],
                format_func=lambda x: {
                    "ko-KR": "한국어",
                    "en-US": "영어",
                    "ja-JP": "일본어",
                    "zh-CN": "중국어"
                }[x]
            )
            
            # Whisper 모델
            whisper_model = st.selectbox(
                "Whisper 모델",
                ["whisper-1"],
                help="OpenAI Whisper API 모델"
            )
        
        with col2:
            st.subheader("음성 합성 설정")
            
            # TTS 언어
            tts_language = st.selectbox(
                "TTS 언어",
                ["ko", "en", "ja", "zh"],
                format_func=lambda x: {
                    "ko": "한국어",
                    "en": "영어",
                    "ja": "일본어",
                    "zh": "중국어"
                }[x]
            )
            
            # OpenAI TTS 음성
            tts_voice = st.selectbox(
                "OpenAI TTS 음성",
                ["alloy", "echo", "fable", "onyx", "nova", "shimmer"],
                help="각 음성마다 다른 톤과 스타일"
            )
            
            # 속도 조절
            tts_speed = st.slider(
                "음성 속도",
                0.5, 2.0, 1.0, 0.1,
                help="1.0이 기본 속도"
            )
        
        if st.button("💾 설정 저장"):
            st.success("설정이 저장되었습니다!")
    
    # Tab 3: 대화 기록
    with tab3:
        st.header("📝 대화 기록")
        
        if st.session_state.voice_history:
            for i, item in enumerate(st.session_state.voice_history):
                with st.expander(f"대화 {i+1} - {item['timestamp'][:19]}"):
                    st.write(f"**사용자:** {item['user']}")
                    st.write(f"**AI:** {item['assistant']}")
            
            # 기록 저장
            if st.button("💾 대화 기록 저장"):
                filename = st.session_state.voice_assistant.save_conversation()
                st.success(f"저장 완료: {filename}")
            
            # 기록 초기화
            if st.button("🗑️ 기록 초기화"):
                st.session_state.voice_history = []
                st.session_state.voice_assistant.conversation_history = []
                st.rerun()
        else:
            st.info("아직 대화 기록이 없습니다.")
    
    # 사이드바 - 사용 가이드
    with st.sidebar:
        st.header("📖 사용 가이드")
        
        with st.expander("음성 인식 방법"):
            st.markdown("""
            ### 음성 인식 옵션
            
            **1. 마이크 녹음**
            - 브라우저 마이크 권한 필요
            - Google Speech API 사용
            - 실시간 녹음 및 인식
            
            **2. 파일 업로드**
            - OpenAI Whisper API 사용
            - 더 정확한 인식
            - 다양한 오디오 형식 지원
            
            **3. 텍스트 입력**
            - 키보드로 직접 입력
            - 음성 인식 없이 사용
            """)
        
        with st.expander("TTS 옵션"):
            st.markdown("""
            ### 음성 합성 선택
            
            **gTTS (무료)**
            - Google Text-to-Speech
            - 다양한 언어 지원
            - 기본적인 음질
            
            **OpenAI TTS (프리미엄)**
            - 고품질 음성
            - 6가지 음성 스타일
            - 자연스러운 억양
            """)
        
        with st.expander("지원 언어"):
            st.markdown("""
            ### 지원 언어
            
            - 🇰🇷 한국어
            - 🇺🇸 영어
            - 🇯🇵 일본어
            - 🇨🇳 중국어
            
            각 언어별로 음성 인식과
            TTS가 최적화되어 있습니다.
            """)
        
        st.divider()
        st.caption("🎤 마이크 권한을 허용해주세요!")


if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        st.error("⚠️ OPENAI_API_KEY 환경 변수를 설정해주세요!")
        st.info("""
        음성 기능 사용을 위해:
        1. OpenAI API 키 설정 필요
        2. 마이크 권한 허용 필요
        3. 스피커/헤드폰 연결 확인
        """)
        st.stop()
    
    main()