# 📚 Lesson 1: 프롬프트 엔지니어링 완벽 가이드

## 🎯 학습 목표
이 레슨을 완료하면 다음을 할 수 있게 됩니다:
- ChatGPT를 효과적으로 활용하는 프롬프트 작성
- Zero-shot과 Few-shot의 차이 이해 및 활용
- Temperature 조절로 창의성 컨트롤
- Chain-of-Thought로 복잡한 문제 해결

## 📖 핵심 개념 설명

### 1. Zero-shot Prompting
**정의**: 예시 없이 바로 질문하는 방식

```python
# 예시 코드
prompt = "다음 문장을 영어로 번역해줘: 안녕하세요"
# AI가 예시 없이도 번역을 수행
```

**언제 사용?**
- 간단한 작업
- 일반적인 지식 질문
- 빠른 답변이 필요할 때

### 2. Few-shot Prompting
**정의**: 몇 가지 예시를 제공한 후 질문

```python
# 예시 코드
prompt = """
예시:
입력: 사과 -> 출력: 빨간색
입력: 바나나 -> 출력: 노란색
입력: 포도 -> 출력: ?
"""
```

**언제 사용?**
- 특정 형식의 출력이 필요할 때
- 패턴을 학습시켜야 할 때
- 일관된 스타일이 중요할 때

### 3. Chain-of-Thought (CoT)
**정의**: 단계별 사고 과정을 보여주는 방식

```python
# 예시 코드
prompt = """
문제: 철수는 사과 5개를 가지고 있었습니다. 
영희에게 2개를 주고, 동생에게 1개를 주었습니다. 
철수에게 남은 사과는 몇 개일까요?

단계별로 생각해봅시다:
1. 처음 가진 사과: 5개
2. 영희에게 준 사과: 2개
3. 동생에게 준 사과: 1개
4. 계산: 5 - 2 - 1 = 2개
답: 2개
"""
```

### 4. Temperature 파라미터
**정의**: AI 응답의 창의성/무작위성 조절

| Temperature | 특징 | 사용 예시 |
|------------|------|----------|
| 0.0 | 매우 일관적, 예측 가능 | 수학 문제, 번역 |
| 0.3 | 약간의 변화, 안정적 | 기술 문서, 코드 생성 |
| 0.7 | 균형잡힌 창의성 | 일반 대화, 설명 |
| 1.0 | 매우 창의적, 예측 불가 | 스토리 생성, 브레인스토밍 |

## 💻 실습 코드 분석

### 핵심 함수 설명

```python
def zero_shot_prompting(self, question: str) -> str:
    """
    Zero-shot 프롬프팅 구현
    
    Args:
        question: 사용자의 질문
    
    Returns:
        AI의 응답
    
    동작 원리:
    1. 사용자 질문을 바로 API에 전송
    2. Temperature 0.7로 균형잡힌 응답 생성
    3. 결과 반환
    """
```

## 🔥 실습 과제

### 과제 1: Zero-shot 연습
```python
# TODO: 다음 질문들로 Zero-shot 테스트
questions = [
    "Python의 장점 3가지 알려줘",
    "AI와 머신러닝의 차이점은?",
    "REST API란 무엇인가?"
]
```

### 과제 2: Few-shot 템플릿 만들기
```python
# TODO: 감정 분석 Few-shot 템플릿 완성하기
template = """
텍스트: 오늘 날씨가 정말 좋네요!
감정: 긍정

텍스트: 시험에 떨어져서 속상해요.
감정: 부정

텍스트: [여기에 분석할 텍스트]
감정: ?
"""
```

### 과제 3: Temperature 실험
```python
# TODO: 같은 질문에 다른 temperature 적용
question = "미래의 AI 기술에 대해 상상해봐"
temperatures = [0.1, 0.5, 0.9]
# 각 temperature의 결과 비교
```

## 📊 학습 체크포인트

### ✅ 이해도 체크
- [ ] Zero-shot과 Few-shot의 차이를 설명할 수 있다
- [ ] Temperature가 0일 때와 1일 때의 차이를 안다
- [ ] Chain-of-Thought가 유용한 상황을 3가지 이상 말할 수 있다
- [ ] Role-based prompting의 개념을 이해한다

### 🎯 실습 완료
- [ ] 01_prompt_engineering.py 전체 실행
- [ ] 각 프롬프팅 기법 테스트
- [ ] 자신만의 프롬프트 3개 이상 작성
- [ ] Temperature 실험 완료

## 🚀 심화 학습

### 고급 프롬프트 패턴

1. **Role Playing (역할 부여)**
```python
prompt = "당신은 10년 경력의 Python 개발자입니다. 초보자에게 설명하듯이..."
```

2. **Output Formatting (출력 형식 지정)**
```python
prompt = "다음 형식으로 답변해주세요: JSON 형태로 {title:..., summary:..., tags:[...]}"
```

3. **Constraint Setting (제약 조건)**
```python
prompt = "100자 이내로 요약해주세요. 전문 용어는 사용하지 마세요."
```

## 💡 프로 팁

### 효과적인 프롬프트 작성법
1. **명확하고 구체적으로**: 모호한 질문 피하기
2. **컨텍스트 제공**: 배경 정보 포함
3. **예시 활용**: Few-shot으로 원하는 형식 보여주기
4. **단계별 지시**: 복잡한 작업은 나누기

### 흔한 실수와 해결법
| 실수 | 해결법 |
|------|--------|
| 너무 긴 프롬프트 | 핵심만 간결하게 |
| 모호한 지시 | 구체적인 요구사항 명시 |
| 일관성 없는 예시 | 패턴이 명확한 예시 사용 |

## 📚 추가 학습 자료

### 필독 자료
- [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Prompt Engineering 베스트 프랙티스](https://www.promptingguide.ai/)

### 연습 사이트
- [ChatGPT Prompt Examples](https://github.com/f/awesome-chatgpt-prompts)
- [Learn Prompting](https://learnprompting.org/)

## 🎓 다음 레슨 미리보기

**Lesson 2: Streamlit으로 AI 채팅 앱 만들기**
- Streamlit 기초
- 세션 상태 관리
- 실시간 채팅 UI 구현
- 채팅 기록 저장

---

**질문이 있으면 GitHub Issues에 남겨주세요!** 💬