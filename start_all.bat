@echo off
echo ================================================
echo   Microsoft AI Learning - 전체 시스템 실행
echo ================================================
echo.

REM API 키 확인
if not exist .env (
    echo [ERROR] .env 파일이 없습니다!
    echo.
    echo 1. .env.example 파일을 .env로 복사하세요
    echo 2. OPENAI_API_KEY=your-api-key-here 추가
    echo.
    pause
    exit /b 1
)

echo 실행할 애플리케이션을 선택하세요:
echo.
echo 1. 프롬프트 엔지니어링 실습
echo 2. AI 채팅 애플리케이션
echo 3. RAG 시스템 (문서 Q&A)
echo 4. LangChain 에이전트
echo 5. 이미지 생성 (DALL-E)
echo 6. 음성 어시스턴트
echo 7. REST API 서버
echo 8. 모든 앱 동시 실행
echo 0. 종료
echo.

set /p choice="선택 (0-8): "

if "%choice%"=="1" (
    echo.
    echo [프롬프트 엔지니어링 실습 시작]
    python 01_prompt_engineering.py
) else if "%choice%"=="2" (
    echo.
    echo [AI 채팅 애플리케이션 시작]
    streamlit run 02_ai_chat_app.py
) else if "%choice%"=="3" (
    echo.
    echo [RAG 시스템 시작]
    streamlit run 03_rag_system.py
) else if "%choice%"=="4" (
    echo.
    echo [LangChain 에이전트 시작]
    streamlit run 04_langchain_agents.py
) else if "%choice%"=="5" (
    echo.
    echo [이미지 생성 앱 시작]
    streamlit run 05_image_generation.py
) else if "%choice%"=="6" (
    echo.
    echo [음성 어시스턴트 시작]
    streamlit run 06_voice_assistant.py
) else if "%choice%"=="7" (
    echo.
    echo [REST API 서버 시작]
    python 07_api_server.py
) else if "%choice%"=="8" (
    echo.
    echo [모든 앱 동시 실행]
    echo.
    echo API 서버 시작 중...
    start cmd /k python 07_api_server.py
    timeout /t 3
    
    echo 채팅 앱 시작 중...
    start cmd /k streamlit run 02_ai_chat_app.py --server.port 8501
    timeout /t 2
    
    echo RAG 시스템 시작 중...
    start cmd /k streamlit run 03_rag_system.py --server.port 8502
    timeout /t 2
    
    echo LangChain 에이전트 시작 중...
    start cmd /k streamlit run 04_langchain_agents.py --server.port 8503
    timeout /t 2
    
    echo 이미지 생성 앱 시작 중...
    start cmd /k streamlit run 05_image_generation.py --server.port 8504
    timeout /t 2
    
    echo 음성 어시스턴트 시작 중...
    start cmd /k streamlit run 06_voice_assistant.py --server.port 8505
    
    echo.
    echo ================================================
    echo   모든 앱이 실행되었습니다!
    echo ================================================
    echo.
    echo 접속 URL:
    echo - API 서버:        http://localhost:8000
    echo - 채팅 앱:         http://localhost:8501
    echo - RAG 시스템:      http://localhost:8502
    echo - LangChain:       http://localhost:8503
    echo - 이미지 생성:     http://localhost:8504
    echo - 음성 어시스턴트: http://localhost:8505
    echo.
) else if "%choice%"=="0" (
    echo.
    echo 프로그램을 종료합니다.
    exit /b 0
) else (
    echo.
    echo 잘못된 선택입니다.
    pause
    goto :eof
)

pause