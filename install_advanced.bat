@echo off
echo ================================================
echo   고급 AI 기능 패키지 설치
echo ================================================
echo.

echo [INFO] 고급 기능을 위한 추가 패키지를 설치합니다...
echo.
echo 설치할 패키지:
echo - RAG 시스템 (ChromaDB, PDF 처리)
echo - LangChain 에이전트
echo - 이미지 생성 (DALL-E)
echo - 음성 처리 (Whisper, TTS)
echo - FastAPI 서버
echo.

pip install -r requirements_advanced.txt

echo.
echo ================================================
echo   설치 완료!
echo ================================================
echo.
echo 다음 명령으로 앱을 실행하세요:
echo - start_all.bat
echo.
pause