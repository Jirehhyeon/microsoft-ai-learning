# ⚙️ 환경 설정 완벽 가이드

## 🚀 빠른 시작 (5분 완성)

### Windows 사용자
```bash
# 1. 프로젝트 폴더로 이동
cd microsoft-ai-learning

# 2. 가상환경 생성
python -m venv venv

# 3. 가상환경 활성화
venv\Scripts\activate

# 4. 패키지 설치
pip install -r requirements.txt

# 5. 환경변수 파일 생성
copy .env.example .env

# 6. 첫 실행!
python 01_prompt_engineering.py
```

### Mac/Linux 사용자
```bash
# 1. 프로젝트 폴더로 이동
cd microsoft-ai-learning

# 2. 가상환경 생성
python3 -m venv venv

# 3. 가상환경 활성화
source venv/bin/activate

# 4. 패키지 설치
pip install -r requirements.txt

# 5. 환경변수 파일 생성
cp .env.example .env

# 6. 첫 실행!
python 01_prompt_engineering.py
```

## 📋 단계별 상세 설명

### Step 1: Python 설치 확인
```bash
# Python 버전 확인 (3.10 이상 필요)
python --version

# pip 업그레이드
python -m pip install --upgrade pip
```

**Python이 없다면?**
- [python.org](https://python.org) 에서 다운로드
- 설치 시 "Add Python to PATH" 체크 필수!

### Step 2: Git 설치 확인
```bash
# Git 버전 확인
git --version
```

**Git이 없다면?**
- [git-scm.com](https://git-scm.com) 에서 다운로드

### Step 3: 가상환경 이해하기

**왜 가상환경을 사용하나요?**
- 프로젝트별로 독립된 패키지 관리
- 시스템 Python에 영향 없음
- 패키지 버전 충돌 방지

**가상환경 명령어**
```bash
# 활성화 (Windows)
venv\Scripts\activate

# 활성화 (Mac/Linux)
source venv/bin/activate

# 비활성화 (모든 OS)
deactivate

# 가상환경 삭제 후 재생성
rmdir /s venv  # Windows
rm -rf venv    # Mac/Linux
python -m venv venv
```

### Step 4: OpenAI API 키 설정

#### 1. API 키 발급
1. [platform.openai.com](https://platform.openai.com) 접속
2. 회원가입 또는 로그인
3. 우측 상단 프로필 → View API keys
4. "Create new secret key" 클릭
5. 키 복사 (sk-로 시작하는 문자열)

#### 2. .env 파일 설정
```bash
# .env 파일 열기 (Windows)
notepad .env

# .env 파일 열기 (Mac/Linux)
nano .env
```

**.env 파일 내용:**
```env
# OpenAI API 설정
OPENAI_API_KEY=sk-여기에_복사한_API_키_붙여넣기

# 모델 설정 (선택사항)
OPENAI_MODEL=gpt-3.5-turbo

# 고급 설정 (선택사항)
MAX_TOKENS=1000
TEMPERATURE=0.7
```

#### 3. API 키 보안 주의사항
- ⚠️ **절대 GitHub에 올리지 마세요!**
- .gitignore에 .env 포함 확인
- API 키는 비밀번호처럼 관리

## 🔧 패키지 설치 문제 해결

### 자주 발생하는 에러와 해결법

#### 1. "No module named 'openai'" 에러
```bash
# 해결법
pip install openai --upgrade
```

#### 2. "Microsoft Visual C++ 14.0 is required" 에러 (Windows)
```bash
# 해결법 1: 사전 빌드된 패키지 설치
pip install --only-binary :all: chromadb

# 해결법 2: Visual Studio Build Tools 설치
# https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022
```

#### 3. "Permission denied" 에러
```bash
# 해결법 (관리자 권한으로 설치)
pip install --user -r requirements.txt
```

#### 4. SSL 인증서 에러
```bash
# 해결법
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

## 📦 패키지별 설치 확인

### 필수 패키지 개별 테스트
```python
# test_imports.py 파일 생성
import sys

packages = [
    'openai',
    'langchain',
    'streamlit',
    'chromadb',
    'fastapi',
    'tiktoken'
]

for package in packages:
    try:
        __import__(package)
        print(f"✅ {package} 설치 완료")
    except ImportError:
        print(f"❌ {package} 설치 필요")
```

실행:
```bash
python test_imports.py
```

## 🌐 프록시 설정 (회사/학교 네트워크)

### pip 프록시 설정
```bash
# Windows
set HTTP_PROXY=http://proxy.company.com:8080
set HTTPS_PROXY=http://proxy.company.com:8080
pip install -r requirements.txt

# Mac/Linux
export HTTP_PROXY=http://proxy.company.com:8080
export HTTPS_PROXY=http://proxy.company.com:8080
pip install -r requirements.txt
```

## 💻 IDE 추천 설정

### VS Code 설정
1. Python 확장 설치
2. `.vscode/settings.json` 생성:
```json
{
    "python.defaultInterpreterPath": "./venv/Scripts/python.exe",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "editor.formatOnSave": true
}
```

### PyCharm 설정
1. File → Settings → Project → Python Interpreter
2. 톱니바퀴 → Add → Existing Environment
3. venv/Scripts/python.exe 선택

## 🐛 디버깅 팁

### 로그 레벨 설정
```python
import logging

# .env 파일에 추가
LOG_LEVEL=DEBUG  # INFO, WARNING, ERROR

# 코드에서 사용
logging.basicConfig(level=os.getenv('LOG_LEVEL', 'INFO'))
```

### API 호출 디버깅
```python
# OpenAI API 호출 로그 보기
import openai
openai.log = "debug"
```

## 🏃‍♂️ 실행 스크립트

### Windows 배치 파일 (run.bat)
```batch
@echo off
echo AI 학습 프로젝트 시작...
call venv\Scripts\activate
python 01_prompt_engineering.py
pause
```

### Mac/Linux 쉘 스크립트 (run.sh)
```bash
#!/bin/bash
echo "AI 학습 프로젝트 시작..."
source venv/bin/activate
python 01_prompt_engineering.py
```

실행 권한 부여:
```bash
chmod +x run.sh
./run.sh
```

## 📊 설치 확인 체크리스트

### 기본 환경
- [ ] Python 3.10+ 설치
- [ ] pip 최신 버전
- [ ] Git 설치
- [ ] 가상환경 생성 및 활성화

### 패키지
- [ ] openai 설치
- [ ] langchain 설치
- [ ] streamlit 설치
- [ ] chromadb 설치
- [ ] fastapi 설치

### API 설정
- [ ] OpenAI 계정 생성
- [ ] API 키 발급
- [ ] .env 파일 생성
- [ ] API 키 입력

### 테스트
- [ ] 01_prompt_engineering.py 실행
- [ ] Streamlit 앱 실행
- [ ] API 호출 성공

## 🆘 그래도 안 되면?

### 도움 받기
1. **GitHub Issues**: 에러 메시지와 함께 이슈 등록
2. **Discord**: 실시간 도움 요청
3. **Stack Overflow**: 태그 #openai #langchain

### 문제 보고 템플릿
```markdown
## 환경
- OS: Windows 10 / Mac / Linux
- Python 버전: 3.10.x
- 에러 발생 파일: 01_prompt_engineering.py

## 에러 메시지
```
여기에 에러 메시지 복사
```

## 시도한 해결 방법
1. pip 업그레이드
2. 패키지 재설치
```

---

**설정 완료! 이제 학습을 시작하세요!** 🚀