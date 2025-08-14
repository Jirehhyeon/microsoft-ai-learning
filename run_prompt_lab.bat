@echo off
echo ========================================
echo   Microsoft AI Learning - Prompt Lab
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

echo [INFO] 프롬프트 엔지니어링 실습을 시작합니다...
echo.
python 01_prompt_engineering.py

echo.
echo ========================================
echo   실습 완료!
echo ========================================
pause