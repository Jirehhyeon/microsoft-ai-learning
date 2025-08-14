"""
Microsoft AI Learning - Image Generation with DALL-E
텍스트 프롬프트로 이미지를 생성하는 AI 시스템
"""

import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from PIL import Image
import requests
from io import BytesIO
import base64
from datetime import datetime
import json
from typing import List, Dict, Optional
import matplotlib.pyplot as plt
import numpy as np

# 환경 변수 로드
load_dotenv()

class ImageGenerationSystem:
    """이미지 생성 시스템"""
    
    def __init__(self):
        """OpenAI 클라이언트 초기화"""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.generation_history = []
    
    def generate_image(
        self,
        prompt: str,
        model: str = "dall-e-3",
        size: str = "1024x1024",
        quality: str = "standard",
        n: int = 1,
        style: str = "vivid"
    ) -> Dict:
        """이미지 생성"""
        try:
            # DALL-E API 호출
            response = self.client.images.generate(
                model=model,
                prompt=prompt,
                size=size,
                quality=quality,
                n=n,
                style=style
            )
            
            # 결과 처리
            images = []
            for image_data in response.data:
                images.append({
                    "url": image_data.url,
                    "revised_prompt": getattr(image_data, 'revised_prompt', prompt)
                })
            
            # 기록 저장
            generation_record = {
                "prompt": prompt,
                "model": model,
                "size": size,
                "quality": quality,
                "style": style,
                "images": images,
                "timestamp": datetime.now().isoformat()
            }
            
            self.generation_history.append(generation_record)
            
            return {
                "success": True,
                "images": images,
                "message": f"{len(images)}개 이미지 생성 완료"
            }
            
        except Exception as e:
            return {
                "success": False,
                "images": [],
                "message": f"이미지 생성 실패: {str(e)}"
            }
    
    def edit_image(
        self,
        image_path: str,
        mask_path: Optional[str],
        prompt: str,
        n: int = 1,
        size: str = "1024x1024"
    ) -> Dict:
        """이미지 편집 (DALL-E 2만 지원)"""
        try:
            response = self.client.images.edit(
                model="dall-e-2",
                image=open(image_path, "rb"),
                mask=open(mask_path, "rb") if mask_path else None,
                prompt=prompt,
                n=n,
                size=size
            )
            
            images = []
            for image_data in response.data:
                images.append({
                    "url": image_data.url,
                    "prompt": prompt
                })
            
            return {
                "success": True,
                "images": images,
                "message": "이미지 편집 완료"
            }
            
        except Exception as e:
            return {
                "success": False,
                "images": [],
                "message": f"이미지 편집 실패: {str(e)}"
            }
    
    def create_variation(
        self,
        image_path: str,
        n: int = 1,
        size: str = "1024x1024"
    ) -> Dict:
        """이미지 변형 생성 (DALL-E 2만 지원)"""
        try:
            response = self.client.images.create_variation(
                model="dall-e-2",
                image=open(image_path, "rb"),
                n=n,
                size=size
            )
            
            images = []
            for image_data in response.data:
                images.append({
                    "url": image_data.url
                })
            
            return {
                "success": True,
                "images": images,
                "message": f"{n}개 변형 이미지 생성 완료"
            }
            
        except Exception as e:
            return {
                "success": False,
                "images": [],
                "message": f"이미지 변형 실패: {str(e)}"
            }
    
    def enhance_prompt(self, basic_prompt: str) -> str:
        """프롬프트 향상"""
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system",
                        "content": "당신은 DALL-E 프롬프트 전문가입니다. 사용자의 기본 프롬프트를 더 상세하고 창의적으로 향상시켜주세요."
                    },
                    {
                        "role": "user",
                        "content": f"다음 프롬프트를 향상시켜주세요: {basic_prompt}"
                    }
                ],
                temperature=0.8,
                max_tokens=200
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return basic_prompt
    
    def save_history(self, filename: str = None) -> str:
        """생성 기록 저장"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"image_generation_history_{timestamp}.json"
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.generation_history, f, ensure_ascii=False, indent=2)
        
        return filename


def download_image(url: str) -> Image.Image:
    """URL에서 이미지 다운로드"""
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))
    return img


def image_to_base64(img: Image.Image) -> str:
    """이미지를 base64로 변환"""
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()


def main():
    """Streamlit 메인 앱"""
    st.set_page_config(
        page_title="AI Image Generation",
        page_icon="🎨",
        layout="wide"
    )
    
    st.title("🎨 AI Image Generation with DALL-E")
    st.markdown("텍스트로 이미지를 생성하는 AI 시스템")
    
    # 세션 상태 초기화
    if "image_system" not in st.session_state:
        st.session_state.image_system = ImageGenerationSystem()
    
    if "generated_images" not in st.session_state:
        st.session_state.generated_images = []
    
    # 탭 생성
    tab1, tab2, tab3, tab4 = st.tabs(["🎨 이미지 생성", "✏️ 이미지 편집", "🔄 변형 생성", "📊 갤러리"])
    
    # Tab 1: 이미지 생성
    with tab1:
        st.header("텍스트로 이미지 생성")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # 프롬프트 입력
            prompt = st.text_area(
                "프롬프트 입력",
                placeholder="예: 밤하늘 아래 빛나는 도시의 미래적인 스카이라인, 네온 불빛, 사이버펑크 스타일",
                height=100
            )
            
            # 프롬프트 향상
            col1_1, col1_2 = st.columns(2)
            with col1_1:
                if st.button("✨ 프롬프트 향상", use_container_width=True):
                    if prompt:
                        with st.spinner("프롬프트 향상 중..."):
                            enhanced = st.session_state.image_system.enhance_prompt(prompt)
                            st.session_state.enhanced_prompt = enhanced
            
            with col1_2:
                if st.button("🎯 예시 프롬프트", use_container_width=True):
                    examples = [
                        "유화 스타일의 평화로운 일본 정원, 벚꽃이 만개한 봄날",
                        "스팀펑크 스타일의 기계 드래곤, 황동과 구리 재질, 상세한 기어와 파이프",
                        "미니멀리즘 스타일의 추상 예술, 파스텔 색상, 기하학적 도형",
                        "판타지 세계의 마법 도서관, 빛나는 책들, 신비로운 분위기"
                    ]
                    st.session_state.example_prompt = np.random.choice(examples)
            
            # 향상된 프롬프트 표시
            if "enhanced_prompt" in st.session_state:
                st.info(f"✨ 향상된 프롬프트:\n{st.session_state.enhanced_prompt}")
                if st.button("사용하기"):
                    prompt = st.session_state.enhanced_prompt
            
            # 예시 프롬프트 표시
            if "example_prompt" in st.session_state:
                st.info(f"🎯 예시:\n{st.session_state.example_prompt}")
                if st.button("예시 사용"):
                    prompt = st.session_state.example_prompt
        
        with col2:
            st.subheader("⚙️ 설정")
            
            model = st.selectbox(
                "모델",
                ["dall-e-3", "dall-e-2"],
                help="DALL-E 3가 더 고품질 이미지 생성"
            )
            
            if model == "dall-e-3":
                size_options = ["1024x1024", "1024x1792", "1792x1024"]
                quality = st.select_slider(
                    "품질",
                    ["standard", "hd"],
                    help="HD는 더 높은 품질 (비용 증가)"
                )
                style = st.select_slider(
                    "스타일",
                    ["vivid", "natural"],
                    help="vivid: 생동감, natural: 자연스러움"
                )
                n = 1  # DALL-E 3는 한 번에 1개만
            else:
                size_options = ["256x256", "512x512", "1024x1024"]
                quality = "standard"
                style = "vivid"
                n = st.slider("생성 개수", 1, 4, 1)
            
            size = st.selectbox("이미지 크기", size_options)
        
        # 생성 버튼
        if st.button("🎨 이미지 생성", type="primary", use_container_width=True):
            if prompt:
                with st.spinner("이미지 생성 중... (10-20초 소요)"):
                    result = st.session_state.image_system.generate_image(
                        prompt=prompt,
                        model=model,
                        size=size,
                        quality=quality,
                        n=n,
                        style=style
                    )
                    
                    if result["success"]:
                        st.success(result["message"])
                        
                        # 이미지 표시
                        for i, img_data in enumerate(result["images"]):
                            st.image(img_data["url"], caption=f"생성된 이미지 {i+1}")
                            
                            # 수정된 프롬프트 표시
                            if img_data.get("revised_prompt"):
                                with st.expander("실제 사용된 프롬프트"):
                                    st.text(img_data["revised_prompt"])
                            
                            # 다운로드 버튼
                            img = download_image(img_data["url"])
                            img_base64 = image_to_base64(img)
                            
                            st.download_button(
                                label=f"💾 이미지 {i+1} 다운로드",
                                data=base64.b64decode(img_base64),
                                file_name=f"generated_image_{i+1}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
                                mime="image/png"
                            )
                            
                            # 갤러리에 추가
                            st.session_state.generated_images.append({
                                "url": img_data["url"],
                                "prompt": prompt,
                                "revised_prompt": img_data.get("revised_prompt"),
                                "timestamp": datetime.now().isoformat(),
                                "settings": {
                                    "model": model,
                                    "size": size,
                                    "quality": quality,
                                    "style": style
                                }
                            })
                    else:
                        st.error(result["message"])
            else:
                st.warning("프롬프트를 입력해주세요!")
    
    # Tab 2: 이미지 편집
    with tab2:
        st.header("이미지 편집 (DALL-E 2)")
        st.info("원본 이미지의 일부를 AI로 편집합니다. (DALL-E 2만 지원)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            uploaded_image = st.file_uploader(
                "원본 이미지 업로드",
                type=['png', 'jpg', 'jpeg'],
                key="edit_image"
            )
            
            if uploaded_image:
                st.image(uploaded_image, caption="원본 이미지")
        
        with col2:
            uploaded_mask = st.file_uploader(
                "마스크 이미지 업로드 (선택사항)",
                type=['png'],
                key="mask_image",
                help="편집할 영역을 표시한 마스크 (투명 부분이 편집됨)"
            )
            
            if uploaded_mask:
                st.image(uploaded_mask, caption="마스크 이미지")
        
        edit_prompt = st.text_area(
            "편집 프롬프트",
            placeholder="편집할 내용을 설명하세요",
            key="edit_prompt"
        )
        
        if st.button("✏️ 이미지 편집", disabled=not uploaded_image):
            st.info("이미지 편집 기능은 OpenAI API의 추가 설정이 필요합니다.")
    
    # Tab 3: 변형 생성
    with tab3:
        st.header("이미지 변형 생성 (DALL-E 2)")
        st.info("원본 이미지의 변형을 생성합니다. (DALL-E 2만 지원)")
        
        uploaded_variation = st.file_uploader(
            "원본 이미지 업로드",
            type=['png', 'jpg', 'jpeg'],
            key="variation_image"
        )
        
        if uploaded_variation:
            st.image(uploaded_variation, caption="원본 이미지", width=400)
        
        variation_count = st.slider("변형 개수", 1, 4, 1, key="var_count")
        
        if st.button("🔄 변형 생성", disabled=not uploaded_variation):
            st.info("이미지 변형 기능은 OpenAI API의 추가 설정이 필요합니다.")
    
    # Tab 4: 갤러리
    with tab4:
        st.header("📊 생성된 이미지 갤러리")
        
        if st.session_state.generated_images:
            # 갤러리 표시
            cols = st.columns(3)
            for i, img_data in enumerate(st.session_state.generated_images):
                col_idx = i % 3
                with cols[col_idx]:
                    st.image(img_data["url"])
                    st.caption(f"프롬프트: {img_data['prompt'][:50]}...")
                    
                    with st.expander("상세 정보"):
                        st.json(img_data["settings"])
                        st.text(f"생성 시간: {img_data['timestamp']}")
            
            # 기록 저장
            if st.button("💾 갤러리 기록 저장"):
                filename = st.session_state.image_system.save_history()
                st.success(f"저장 완료: {filename}")
        else:
            st.info("아직 생성된 이미지가 없습니다.")
    
    # 사이드바 - 사용 가이드
    with st.sidebar:
        st.header("📖 사용 가이드")
        
        with st.expander("프롬프트 작성 팁"):
            st.markdown("""
            ### 효과적인 프롬프트 작성법
            
            **1. 구체적으로 작성**
            - ❌ "고양이"
            - ✅ "창가에 앉아있는 흰색 페르시안 고양이, 햇빛, 포토리얼리스틱"
            
            **2. 스타일 명시**
            - 유화, 수채화, 디지털 아트
            - 사진, 3D 렌더링, 애니메이션
            - 미니멀리즘, 초현실주의
            
            **3. 디테일 추가**
            - 조명: 황금 시간대, 네온 조명
            - 분위기: 평화로운, 드라마틱한
            - 색상: 파스텔 톤, 비비드한
            
            **4. 참고 스타일**
            - "~스타일로" (반 고흐 스타일로)
            - "~느낌의" (스튜디오 지브리 느낌의)
            """)
        
        with st.expander("모델 비교"):
            st.markdown("""
            ### DALL-E 3 vs DALL-E 2
            
            **DALL-E 3**
            - ✅ 더 높은 품질
            - ✅ 텍스트 렌더링 개선
            - ✅ 프롬프트 이해도 향상
            - ❌ 비용 증가
            
            **DALL-E 2**
            - ✅ 빠른 생성
            - ✅ 편집/변형 기능
            - ✅ 저렴한 비용
            - ❌ 상대적으로 낮은 품질
            """)
        
        st.divider()
        st.caption("💡 Tip: 프롬프트 향상 기능을 활용하세요!")


if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        st.error("⚠️ OPENAI_API_KEY 환경 변수를 설정해주세요!")
        st.stop()
    
    main()