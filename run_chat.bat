@echo off
echo ========================================
echo   Microsoft AI Learning - Chat App
echo ========================================
echo.

REM API 키 확인
if not exist .env (
    echo [ERROR] .env 파일이 없습니다!
    echo.
    echo 1. .env.example 파일을 .env로 복사하세요
    echo 2. OpenAI API 키를 추가하세요
    echo.
    pause
    exit /b 1
)

echo [INFO] AI 채팅 애플리케이션을 시작합니다...
echo.
streamlit run 02_ai_chat_app.py

pause