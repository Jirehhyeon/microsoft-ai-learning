"""
Microsoft AI Learning - LangChain Agents System
도구를 사용하는 고급 AI 에이전트 시스템
"""

import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import tool
from langchain.memory import ConversationBufferMemory
from langchain.callbacks.streaming_stdout_final_only import FinalStreamingStdOutCallbackHandler
import requests
import json
import math
from datetime import datetime
from typing import Dict, List, Any

# 환경 변수 로드
load_dotenv()

# 커스텀 도구 정의
@tool
def calculator(expression: str) -> str:
    """수학 계산을 수행합니다. 예: calculator("2 + 2")"""
    try:
        # 안전한 수학 연산만 허용
        allowed_names = {
            k: v for k, v in math.__dict__.items() if not k.startswith("__")
        }
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return f"계산 결과: {result}"
    except Exception as e:
        return f"계산 오류: {str(e)}"

@tool
def weather_tool(city: str) -> str:
    """도시의 현재 날씨 정보를 가져옵니다."""
    # OpenWeatherMap API 사용 (실제 구현시 API 키 필요)
    try:
        # 데모용 가짜 데이터
        weather_data = {
            "서울": "맑음, 25°C, 습도 60%",
            "부산": "흐림, 22°C, 습도 70%",
            "뉴욕": "비, 18°C, 습도 85%",
            "도쿄": "구름조금, 23°C, 습도 65%",
            "런던": "안개, 15°C, 습도 90%"
        }
        
        if city in weather_data:
            return f"{city}의 날씨: {weather_data[city]}"
        else:
            return f"{city}의 날씨 정보를 찾을 수 없습니다. (데모 데이터)"
    except Exception as e:
        return f"날씨 정보 조회 실패: {str(e)}"

@tool
def get_current_time(timezone: str = "KST") -> str:
    """현재 시간을 반환합니다."""
    from datetime import datetime
    import pytz
    
    try:
        if timezone == "KST":
            tz = pytz.timezone('Asia/Seoul')
        elif timezone == "EST":
            tz = pytz.timezone('America/New_York')
        elif timezone == "PST":
            tz = pytz.timezone('America/Los_Angeles')
        else:
            tz = pytz.UTC
        
        current_time = datetime.now(tz)
        return f"현재 시간 ({timezone}): {current_time.strftime('%Y-%m-%d %H:%M:%S')}"
    except Exception as e:
        return f"시간 조회 실패: {str(e)}"

@tool
def python_repl(code: str) -> str:
    """Python 코드를 실행합니다. 간단한 코드만 실행 가능합니다."""
    try:
        # 안전을 위해 제한된 환경에서 실행
        local_vars = {}
        exec(code, {"__builtins__": {"print": print, "len": len, "range": range}}, local_vars)
        
        # 결과 반환
        if local_vars:
            return f"실행 결과: {local_vars}"
        else:
            return "코드가 성공적으로 실행되었습니다."
    except Exception as e:
        return f"코드 실행 오류: {str(e)}"


class AgentSystem:
    """LangChain 에이전트 시스템"""
    
    def __init__(self):
        """에이전트 시스템 초기화"""
        self.llm = ChatOpenAI(
            temperature=0.3,
            model="gpt-3.5-turbo",
            streaming=True
        )
        
        # 도구 설정
        self.tools = self.setup_tools()
        
        # 메모리 설정
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # 에이전트 설정
        self.agent_executor = self.setup_agent()
    
    def setup_tools(self) -> List[Tool]:
        """도구 설정"""
        tools = []
        
        # 웹 검색 도구
        search = DuckDuckGoSearchRun()
        tools.append(
            Tool(
                name="WebSearch",
                func=search.run,
                description="웹에서 최신 정보를 검색합니다. 실시간 정보나 최신 뉴스를 찾을 때 사용합니다."
            )
        )
        
        # Wikipedia 도구
        wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
        tools.append(
            Tool(
                name="Wikipedia",
                func=wikipedia.run,
                description="Wikipedia에서 상세한 정보를 검색합니다. 역사, 과학, 인물 등의 백과사전 정보를 찾을 때 사용합니다."
            )
        )
        
        # 커스텀 도구 추가
        tools.extend([
            calculator,
            weather_tool,
            get_current_time,
            python_repl
        ])
        
        return tools
    
    def setup_agent(self) -> AgentExecutor:
        """에이전트 설정"""
        # 프롬프트 템플릿
        prompt = PromptTemplate.from_template("""
        당신은 다양한 도구를 사용할 수 있는 똑똑한 AI 어시스턴트입니다.
        
        사용 가능한 도구:
        {tools}
        
        도구 사용 형식:
        Thought: 무엇을 해야 하는지 생각
        Action: 도구_이름
        Action Input: 도구에 전달할 입력값
        Observation: 도구 실행 결과
        ... (필요한 만큼 반복)
        Thought: 최종 답변 준비
        Final Answer: 사용자에게 전달할 최종 답변
        
        대화 기록:
        {chat_history}
        
        사용자 질문: {input}
        
        {agent_scratchpad}
        """)
        
        # 에이전트 생성
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # 에이전트 실행기 생성
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            max_iterations=5,
            handle_parsing_errors=True
        )
        
        return agent_executor
    
    def run(self, query: str) -> str:
        """에이전트 실행"""
        try:
            response = self.agent_executor.invoke({"input": query})
            return response["output"]
        except Exception as e:
            return f"에이전트 실행 오류: {str(e)}"


def main():
    """Streamlit 메인 앱"""
    st.set_page_config(
        page_title="LangChain Agents",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 LangChain Agents System")
    st.markdown("도구를 사용하는 똑똑한 AI 에이전트")
    
    # 세션 상태 초기화
    if "agent_system" not in st.session_state:
        st.session_state.agent_system = AgentSystem()
    
    if "agent_history" not in st.session_state:
        st.session_state.agent_history = []
    
    # 사이드바
    with st.sidebar:
        st.header("🛠️ 사용 가능한 도구")
        
        tools_info = {
            "🔍 WebSearch": "실시간 웹 검색",
            "📚 Wikipedia": "백과사전 정보 검색",
            "🧮 Calculator": "수학 계산",
            "🌤️ Weather": "날씨 정보 (데모)",
            "⏰ Time": "현재 시간",
            "🐍 Python": "Python 코드 실행"
        }
        
        for tool_name, description in tools_info.items():
            st.info(f"**{tool_name}**\n{description}")
        
        st.divider()
        
        st.header("💡 예시 질문")
        
        example_queries = [
            "서울과 뉴욕의 현재 날씨를 비교해줘",
            "파이썬의 역사와 최신 버전 정보를 알려줘",
            "2의 10제곱은 얼마야?",
            "한국의 현재 시간은?",
            "최근 AI 뉴스를 검색해줘",
            "아인슈타인에 대해 Wikipedia에서 찾아줘"
        ]
        
        for example in example_queries:
            if st.button(example, use_container_width=True):
                st.session_state.pending_query = example
        
        st.divider()
        
        # 채팅 기록 관리
        if st.button("🗑️ 대화 초기화", use_container_width=True):
            st.session_state.agent_history = []
            st.session_state.agent_system.memory.clear()
            st.rerun()
        
        if st.button("💾 대화 저장", use_container_width=True):
            if st.session_state.agent_history:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"agent_history_{timestamp}.json"
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(st.session_state.agent_history, f, ensure_ascii=False, indent=2)
                st.success(f"저장됨: {filename}")
    
    # 메인 채팅 영역
    st.header("💬 에이전트와 대화")
    
    # 채팅 기록 표시
    for item in st.session_state.agent_history:
        with st.chat_message("user"):
            st.write(item["query"])
        
        with st.chat_message("assistant"):
            st.write(item["response"])
            
            if item.get("tools_used"):
                with st.expander("🔧 사용된 도구"):
                    for tool in item["tools_used"]:
                        st.caption(f"• {tool}")
    
    # 예시 쿼리 처리
    if "pending_query" in st.session_state:
        query = st.session_state.pending_query
        del st.session_state.pending_query
    else:
        query = st.chat_input("에이전트에게 질문하세요...")
    
    if query:
        # 사용자 메시지 표시
        with st.chat_message("user"):
            st.write(query)
        
        # 에이전트 응답
        with st.chat_message("assistant"):
            with st.spinner("에이전트가 생각하고 있습니다..."):
                # 도구 사용 추적을 위한 컨테이너
                thought_container = st.container()
                
                # 에이전트 실행
                response = st.session_state.agent_system.run(query)
                
                # 응답 표시
                st.write(response)
                
                # 사용된 도구 표시 (실제 구현시 에이전트 로그에서 추출)
                tools_used = []
                if "검색" in query or "search" in query.lower():
                    tools_used.append("WebSearch")
                if "wikipedia" in query.lower() or "위키" in query:
                    tools_used.append("Wikipedia")
                if any(op in query for op in ["+", "-", "*", "/", "계산"]):
                    tools_used.append("Calculator")
                if "날씨" in query:
                    tools_used.append("Weather")
                if "시간" in query:
                    tools_used.append("Time")
                
                if tools_used:
                    with st.expander("🔧 사용된 도구"):
                        for tool in tools_used:
                            st.caption(f"• {tool}")
        
        # 기록 저장
        st.session_state.agent_history.append({
            "query": query,
            "response": response,
            "tools_used": tools_used,
            "timestamp": datetime.now().isoformat()
        })
    
    # 사용 가이드
    with st.expander("📖 사용 가이드"):
        st.markdown("""
        ### LangChain 에이전트 시스템
        
        이 시스템은 여러 도구를 조합하여 복잡한 작업을 수행할 수 있습니다.
        
        ### 가능한 작업 예시
        
        **🔍 정보 검색**
        - "최신 AI 뉴스를 찾아줘"
        - "파이썬에 대해 Wikipedia에서 검색해줘"
        
        **🧮 계산 및 분석**
        - "2의 10제곱 계산하고 그 결과를 설명해줘"
        - "복리 계산: 원금 100만원, 연 5%, 10년"
        
        **🌍 실시간 정보**
        - "서울의 날씨는?"
        - "뉴욕 현재 시간은?"
        
        **💡 복합 작업**
        - "파이썬의 역사를 검색하고 주요 버전들을 정리해줘"
        - "AI의 장단점을 검색하고 표로 정리해줘"
        
        ### 팁
        - 구체적인 질문이 더 정확한 답변을 생성합니다
        - 여러 도구를 조합한 복잡한 요청도 가능합니다
        - 에이전트는 필요한 도구를 자동으로 선택합니다
        """)


if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        st.error("⚠️ OPENAI_API_KEY 환경 변수를 설정해주세요!")
        st.stop()
    
    main()