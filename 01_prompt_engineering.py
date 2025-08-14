"""
Microsoft AI Learning - Prompt Engineering 실습
프롬프트 엔지니어링 핵심 기법 실습 코드
"""

import os
from dotenv import load_dotenv
from openai import OpenAI
from typing import List, Dict
import json

# 환경 변수 로드
load_dotenv()

class PromptEngineeringLab:
    """프롬프트 엔지니어링 실습 클래스"""
    
    def __init__(self):
        """OpenAI 클라이언트 초기화"""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-3.5-turbo"
    
    def zero_shot_prompting(self, question: str) -> str:
        """Zero-shot 프롬프팅 기법"""
        print("\n🎯 Zero-shot Prompting")
        print("-" * 50)
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": question}
            ],
            temperature=0.7
        )
        
        result = response.choices[0].message.content
        print(f"질문: {question}")
        print(f"답변: {result}")
        return result
    
    def few_shot_prompting(self, examples: List[Dict], query: str) -> str:
        """Few-shot 프롬프팅 기법"""
        print("\n📚 Few-shot Prompting")
        print("-" * 50)
        
        # 예시 구성
        prompt = "다음 예시를 참고하여 답변해주세요:\n\n"
        for example in examples:
            prompt += f"입력: {example['input']}\n"
            prompt += f"출력: {example['output']}\n\n"
        prompt += f"입력: {query}\n출력: "
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        
        result = response.choices[0].message.content
        print(f"예시: {examples}")
        print(f"질문: {query}")
        print(f"답변: {result}")
        return result
    
    def chain_of_thought(self, problem: str) -> str:
        """Chain-of-Thought 프롬프팅 기법"""
        print("\n🔗 Chain-of-Thought Prompting")
        print("-" * 50)
        
        prompt = f"""
        다음 문제를 단계별로 생각해봅시다:
        
        문제: {problem}
        
        단계별 풀이:
        1단계: 문제 분석
        2단계: 필요한 정보 파악
        3단계: 해결 방법 도출
        4단계: 검증
        
        최종 답안:
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )
        
        result = response.choices[0].message.content
        print(f"문제: {problem}")
        print(f"단계별 답변:\n{result}")
        return result
    
    def temperature_experiment(self, prompt: str) -> Dict:
        """Temperature 조절 실험"""
        print("\n🌡️ Temperature 실험")
        print("-" * 50)
        
        results = {}
        temperatures = [0.1, 0.5, 0.9]
        
        for temp in temperatures:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=temp,
                max_tokens=100
            )
            
            result = response.choices[0].message.content
            results[f"temp_{temp}"] = result
            print(f"\nTemperature {temp}:")
            print(result[:200] + "..." if len(result) > 200 else result)
        
        return results
    
    def role_based_prompting(self, role: str, task: str) -> str:
        """역할 기반 프롬프팅"""
        print("\n👤 Role-based Prompting")
        print("-" * 50)
        
        prompt = f"""
        당신은 {role}입니다.
        
        다음 작업을 수행해주세요:
        {task}
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": f"당신은 {role}입니다."},
                {"role": "user", "content": task}
            ],
            temperature=0.7
        )
        
        result = response.choices[0].message.content
        print(f"역할: {role}")
        print(f"작업: {task}")
        print(f"결과:\n{result}")
        return result
    
    def structured_output(self, data_request: str) -> Dict:
        """구조화된 출력 요청"""
        print("\n📊 Structured Output")
        print("-" * 50)
        
        prompt = f"""
        {data_request}
        
        JSON 형식으로 답변해주세요:
        {{
            "topic": "주제",
            "summary": "요약",
            "key_points": ["포인트1", "포인트2", "포인트3"],
            "difficulty": "난이도 (1-10)"
        }}
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        
        result = response.choices[0].message.content
        print(f"요청: {data_request}")
        print(f"구조화된 답변:\n{result}")
        
        try:
            # JSON 파싱 시도
            parsed_result = json.loads(result)
            return parsed_result
        except json.JSONDecodeError:
            return {"raw_response": result}


def main():
    """메인 실행 함수"""
    print("=" * 60)
    print("🚀 Microsoft AI Learning - Prompt Engineering Lab")
    print("=" * 60)
    
    # 실습 인스턴스 생성
    lab = PromptEngineeringLab()
    
    # 1. Zero-shot 프롬프팅
    lab.zero_shot_prompting(
        "Python에서 리스트 컴프리헨션이란 무엇인가요?"
    )
    
    # 2. Few-shot 프롬프팅
    examples = [
        {"input": "사과", "output": "과일"},
        {"input": "당근", "output": "채소"},
        {"input": "치킨", "output": "육류"}
    ]
    lab.few_shot_prompting(examples, "브로콜리")
    
    # 3. Chain-of-Thought
    lab.chain_of_thought(
        "한 농장에 닭이 23마리, 소가 7마리 있습니다. 모든 동물의 다리 수는 총 몇 개인가요?"
    )
    
    # 4. Temperature 실험
    lab.temperature_experiment(
        "인공지능의 미래에 대한 짧은 시를 써주세요."
    )
    
    # 5. 역할 기반 프롬프팅
    lab.role_based_prompting(
        role="10년 경력의 소프트웨어 아키텍트",
        task="마이크로서비스 아키텍처의 장단점을 설명해주세요."
    )
    
    # 6. 구조화된 출력
    lab.structured_output(
        "머신러닝의 지도학습에 대해 설명해주세요."
    )
    
    print("\n" + "=" * 60)
    print("✅ 프롬프트 엔지니어링 실습 완료!")
    print("=" * 60)


if __name__ == "__main__":
    # API 키 확인
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️ OPENAI_API_KEY 환경 변수를 설정해주세요!")
        print("1. .env 파일 생성")
        print("2. OPENAI_API_KEY=your-api-key-here 추가")
    else:
        main()