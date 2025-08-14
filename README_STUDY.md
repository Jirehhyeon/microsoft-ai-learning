# 🚀 AI 학습 프로젝트 - 생성형 AI 마스터하기

> **Microsoft Generative AI for Beginners** 과정 기반 한국어 학습 프로젝트

## 📖 이 프로젝트로 배울 수 있는 것들

### 🎓 핵심 학습 목표
- ✅ **프롬프트 엔지니어링**: ChatGPT를 200% 활용하는 방법
- ✅ **AI 애플리케이션 개발**: 실제 동작하는 AI 앱 만들기
- ✅ **LangChain 프레임워크**: 최신 AI 개발 도구 마스터
- ✅ **RAG 시스템**: 나만의 문서 기반 AI 구축
- ✅ **API 개발**: AI를 API로 서비스하기

## 🗺️ 학습 로드맵

### 📚 Phase 1: 기초 다지기 (1-2주)
1. **프롬프트 엔지니어링 기초**
   - `01_prompt_engineering.py` 학습
   - Zero-shot, Few-shot 이해
   - Temperature 조절 실습

2. **첫 AI 애플리케이션**
   - `02_ai_chat_app.py` 분석
   - Streamlit 기초 학습
   - 채팅 UI 구현 이해

### 🚀 Phase 2: 실전 개발 (2-3주)
3. **RAG 시스템 구축**
   - `03_rag_system.py` 실습
   - 문서 업로드 및 검색
   - 벡터 DB 이해

4. **LangChain 에이전트**
   - `04_langchain_agents.py` 학습
   - 도구 체인 구성
   - 에이전트 시스템 이해

### 🎨 Phase 3: 고급 기능 (2-3주)
5. **멀티모달 AI**
   - `05_image_generation.py` - 이미지 생성
   - `06_voice_assistant.py` - 음성 처리

6. **API 서버 구축**
   - `07_api_server.py` - FastAPI 서버
   - REST API 설계
   - 배포 준비

## 🛠️ 시작하기 전 준비사항

### 1️⃣ 필수 설치 프로그램
```bash
# Python 3.10 이상 설치 확인
python --version

# Git 설치 확인
git --version
```

### 2️⃣ 프로젝트 클론
```bash
# GitHub에서 프로젝트 복사
git clone https://github.com/[your-username]/ai-learning-project.git
cd ai-learning-project
```

### 3️⃣ 가상환경 설정 (권장)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

### 4️⃣ 패키지 설치
```bash
# 기본 패키지 설치
pip install -r requirements.txt

# 고급 기능용 추가 패키지 (선택)
pip install -r requirements_advanced.txt
```

### 5️⃣ API 키 설정
```bash
# .env 파일 생성
copy .env.example .env

# .env 파일 열어서 API 키 입력
# OPENAI_API_KEY=sk-xxxxxxxxxxxxx
```

## 💡 API 키 없이 학습하기

### 📝 코드 분석으로 학습
API 키가 없어도 다음 내용들을 학습할 수 있습니다:
- Python 코드 구조와 패턴
- 클래스 설계 방법
- 함수형 프로그래밍
- 에러 처리 패턴
- 비동기 프로그래밍

### 🎓 이론 학습
각 파일의 주석과 문서를 통해:
- 프롬프트 엔지니어링 이론
- RAG 시스템 아키텍처
- LangChain 프레임워크 구조
- API 설계 원칙

## 📂 프로젝트 구조 설명

```
ai-learning-project/
│
├── 📄 01_prompt_engineering.py  # 프롬프트 기법 학습
├── 📄 02_ai_chat_app.py         # Streamlit 채팅 앱
├── 📄 03_rag_system.py          # RAG 시스템 구현
├── 📄 04_langchain_agents.py    # LangChain 에이전트
├── 📄 05_image_generation.py    # 이미지 생성 AI
├── 📄 06_voice_assistant.py     # 음성 어시스턴트
├── 📄 07_api_server.py          # FastAPI 서버
│
├── 📁 docs/                     # 상세 문서
│   ├── 01_prompt_guide.md      # 프롬프트 가이드
│   ├── 02_streamlit_guide.md   # Streamlit 가이드
│   └── ...
│
├── 📁 examples/                 # 예제 코드
│   ├── simple_chat.py          # 간단한 채팅
│   └── basic_prompt.py         # 기본 프롬프트
│
├── 📄 requirements.txt          # 필수 패키지
├── 📄 .env.example             # 환경변수 예시
└── 📄 README.md                # 프로젝트 소개
```

## 🎯 학습 체크리스트

### Phase 1 체크리스트
- [ ] Python 기초 문법 이해
- [ ] 프롬프트 엔지니어링 개념 이해
- [ ] Zero-shot vs Few-shot 차이 설명 가능
- [ ] Temperature 파라미터 이해
- [ ] 첫 채팅 앱 실행 성공

### Phase 2 체크리스트
- [ ] RAG 시스템 개념 이해
- [ ] 벡터 데이터베이스 이해
- [ ] LangChain 기본 사용법
- [ ] 에이전트와 도구 개념 이해
- [ ] 자신만의 RAG 시스템 구축

### Phase 3 체크리스트
- [ ] 이미지 생성 AI 사용
- [ ] 음성 인식/합성 구현
- [ ] FastAPI로 API 서버 구축
- [ ] 전체 시스템 통합
- [ ] 자신만의 AI 프로젝트 완성

## 💻 실습 가이드

### 🔥 실습 1: 첫 프롬프트 작성
```python
# 01_prompt_engineering.py 실행
python 01_prompt_engineering.py

# 메뉴에서 1번 선택: Zero-shot Prompting
# 질문 입력: "Python으로 Hello World 출력하는 방법 알려줘"
```

### 🔥 실습 2: 채팅 앱 실행
```bash
# Streamlit 앱 실행
streamlit run 02_ai_chat_app.py

# 브라우저에서 http://localhost:8501 접속
# 채팅 모드 선택하고 대화 시작
```

### 🔥 실습 3: RAG 시스템 테스트
```bash
# RAG 시스템 실행
streamlit run 03_rag_system.py

# PDF나 텍스트 파일 업로드
# 문서 내용에 대해 질문하기
```

## 🆘 자주 묻는 질문 (FAQ)

### Q1: OpenAI API 키는 어디서 받나요?
**A:** [platform.openai.com](https://platform.openai.com)에 가입하면 $5 무료 크레딧을 받을 수 있습니다.

### Q2: 패키지 설치 중 에러가 발생해요
**A:** Python 버전을 확인하세요. 3.10 이상이 필요합니다.
```bash
python --version
pip install --upgrade pip
pip install -r requirements.txt
```

### Q3: 한글이 깨져서 나와요
**A:** Windows에서는 UTF-8 설정이 필요합니다:
```bash
chcp 65001
set PYTHONIOENCODING=utf-8
```

### Q4: API 호출 시 에러가 발생해요
**A:** `.env` 파일의 API 키를 확인하고, 크레딧이 남아있는지 확인하세요.

## 📚 추가 학습 자료

### 공식 문서
- [OpenAI Documentation](https://platform.openai.com/docs)
- [LangChain Docs](https://python.langchain.com/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [FastAPI Docs](https://fastapi.tiangolo.com/)

### 추천 강의
- [Microsoft AI for Beginners](https://github.com/microsoft/AI-For-Beginners)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [LangChain 한국어 튜토리얼](https://github.com/teddylee777/langchain-kr)

### 커뮤니티
- [AI 학습 Discord](https://discord.gg/ai-learning)
- [Reddit r/artificial](https://reddit.com/r/artificial)
- [AI 한국 커뮤니티](https://www.facebook.com/groups/AIKorea)

## 🤝 기여하기

학습하면서 발견한 개선사항이나 추가하고 싶은 내용이 있다면:
1. Fork 하기
2. 새 브랜치 만들기 (`git checkout -b feature/amazing-feature`)
3. 변경사항 커밋 (`git commit -m 'Add some amazing feature'`)
4. 브랜치에 푸시 (`git push origin feature/amazing-feature`)
5. Pull Request 열기

## 📝 학습 일지 작성 팁

### 매일 학습 일지 작성하기
```markdown
## 2024-08-14 학습 일지

### 오늘 배운 것
- Zero-shot prompting의 개념
- Temperature 값이 창의성에 미치는 영향

### 실습한 내용
- 01_prompt_engineering.py 실행
- 다양한 프롬프트 테스트

### 어려웠던 점
- Few-shot 예제 작성이 어려웠음

### 내일 할 것
- Streamlit 앱 분석하기
```

## 🎉 완주 후 다음 단계

이 프로젝트를 완료하면:
1. **포트폴리오 프로젝트**: 자신만의 AI 프로젝트 만들기
2. **오픈소스 기여**: LangChain, Streamlit 등에 기여
3. **AI 스타트업**: 학습한 내용으로 서비스 개발
4. **커뮤니티 활동**: 블로그, 유튜브로 지식 공유

## 📞 도움이 필요하면

- **Issues**: GitHub Issues에 질문 남기기
- **Discussions**: GitHub Discussions에서 토론
- **Email**: ai.learning@example.com

---

**🚀 시작이 반입니다! 지금 바로 첫 파일을 실행해보세요!**

```bash
python 01_prompt_engineering.py
```

화이팅! 💪 AI 전문가가 되는 그날까지! 🎯