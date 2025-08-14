# 🚀 Microsoft AI Learning Project

Microsoft Generative AI for Beginners 과정 기반 학습 프로젝트

## 📚 프로젝트 소개

이 프로젝트는 Microsoft Cloud Advocates가 제작한 "Generative AI for Beginners" 과정을 기반으로 생성형 AI의 핵심 개념을 학습하고 실습하기 위해 만들어졌습니다.

## 🎯 학습 목표

- ✅ 프롬프트 엔지니어링 기법 마스터
- ✅ OpenAI API 활용법 습득
- ✅ 실제 AI 애플리케이션 구축
- ✅ LangChain 프레임워크 활용
- ✅ 책임감 있는 AI 개발 방법론 이해

## 🛠️ 기술 스택

- **언어**: Python 3.11+
- **AI 플랫폼**: OpenAI API, Azure OpenAI
- **프레임워크**: Streamlit, FastAPI, LangChain
- **도구**: Jupyter Notebook, VS Code

## 📁 프로젝트 구조

```
microsoft-ai-learning/
│
├── 01_prompt_engineering.py    # 프롬프트 엔지니어링 실습
├── 02_ai_chat_app.py           # Streamlit 채팅 애플리케이션
├── requirements.txt            # 필수 패키지
├── .env.example               # 환경 변수 예시
└── README.md                  # 프로젝트 문서
```

## 🚀 시작하기

### 1. 환경 설정

```bash
# 프로젝트 클론
git clone [repository-url]
cd microsoft-ai-learning

# 가상환경 생성 (선택사항)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# 패키지 설치
pip install -r requirements.txt
```

### 2. API 키 설정

```bash
# .env 파일 생성
copy .env.example .env

# .env 파일 편집하여 API 키 추가
# OPENAI_API_KEY=your-api-key-here
```

### 3. 실습 코드 실행

#### 프롬프트 엔지니어링 실습
```bash
python 01_prompt_engineering.py
```

#### AI 채팅 애플리케이션
```bash
streamlit run 02_ai_chat_app.py
```

## 📚 학습 내용

### 1. 프롬프트 엔지니어링 (`01_prompt_engineering.py`)

프롬프트 엔지니어링의 핵심 기법들을 실습합니다:

- **Zero-shot Prompting**: 예시 없이 직접 질문
- **Few-shot Prompting**: 몇 가지 예시를 제공하여 학습
- **Chain-of-Thought**: 단계별 사고 과정 유도
- **Temperature 조절**: 창의성 레벨 조정
- **Role-based Prompting**: 특정 역할 부여
- **Structured Output**: 구조화된 형식으로 응답

### 2. AI 채팅 애플리케이션 (`02_ai_chat_app.py`)

Streamlit을 활용한 대화형 AI 챗봇:

- **다양한 채팅 모드**: 일반 대화, 코딩 도우미, 창의적 글쓰기 등
- **Temperature 조절**: 실시간 창의성 레벨 조정
- **채팅 기록 저장**: JSON 형식으로 대화 내용 저장
- **통계 대시보드**: 메시지 수, 사용 패턴 분석

## 🎓 학습 자료

### 공식 문서
- [Microsoft Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
- [OpenAI Documentation](https://platform.openai.com/docs)
- [LangChain Documentation](https://python.langchain.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)

### 추가 학습 자료
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [Azure AI Fundamentals](https://docs.microsoft.com/learn/paths/azure-ai-fundamentals/)

## 💡 프롬프트 엔지니어링 팁

### Zero-shot vs Few-shot
- **Zero-shot**: 빠르고 간단한 질문에 적합
- **Few-shot**: 특정 형식이나 스타일이 필요할 때 유용

### Temperature 가이드라인
| Temperature | 용도 | 예시 |
|------------|------|------|
| 0.0 - 0.3 | 정확한 답변 | 수학 문제, 코드 생성 |
| 0.4 - 0.7 | 균형잡힌 답변 | 일반 대화, 설명 |
| 0.8 - 1.0 | 창의적 답변 | 스토리텔링, 브레인스토밍 |

## 🔧 문제 해결

### OpenAI API 키 오류
```
Error: Invalid API key
```
**해결방법**: 
1. `.env` 파일에 올바른 API 키가 있는지 확인
2. API 키에 공백이나 따옴표가 없는지 확인
3. OpenAI 대시보드에서 API 키 상태 확인

### 패키지 설치 오류
```
Error: No module named 'openai'
```
**해결방법**:
```bash
pip install --upgrade openai
pip install -r requirements.txt
```

## 📈 다음 단계

- [ ] RAG (Retrieval Augmented Generation) 구현
- [ ] 벡터 데이터베이스 통합 (ChromaDB, Pinecone)
- [ ] 파인튜닝 실습
- [ ] 멀티모달 AI 애플리케이션
- [ ] AI 에이전트 시스템 구축

## 🤝 기여하기

프로젝트 개선을 위한 제안이나 버그 리포트를 환영합니다!

## 📝 라이선스

이 프로젝트는 MIT 라이선스를 따릅니다.

## 🙏 감사의 글

- Microsoft Cloud Advocates 팀
- OpenAI 팀
- 오픈소스 커뮤니티

---

**작성일**: 2025년 8월 14일  
**작성자**: AI Learning Enthusiast  
**기반 과정**: [Microsoft Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)