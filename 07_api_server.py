"""
Microsoft AI Learning - FastAPI REST API Server
모든 AI 기능을 통합한 RESTful API 서버
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse, FileResponse
from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
import os
from dotenv import load_dotenv
from openai import OpenAI
import chromadb
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from datetime import datetime
import uuid
import json
import asyncio
from contextlib import asynccontextmanager
import tempfile
import shutil
from pathlib import Path
import logging

# 환경 변수 로드
load_dotenv()

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 전역 변수
openai_client = None
vector_store = None
qa_chain = None

# Pydantic 모델 정의
class ChatRequest(BaseModel):
    message: str
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(default=500, ge=1, le=4000)
    model: str = "gpt-3.5-turbo"

class ChatResponse(BaseModel):
    response: str
    message_id: str
    timestamp: str

class ImageGenerationRequest(BaseModel):
    prompt: str
    model: str = "dall-e-3"
    size: str = "1024x1024"
    quality: str = "standard"
    n: int = Field(default=1, ge=1, le=10)
    style: str = "vivid"

class ImageGenerationResponse(BaseModel):
    images: List[Dict[str, str]]
    request_id: str
    timestamp: str

class RAGQueryRequest(BaseModel):
    query: str
    k: int = Field(default=3, ge=1, le=10)

class RAGQueryResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]]
    query_id: str
    timestamp: str

class TTSRequest(BaseModel):
    text: str
    voice: str = "alloy"
    model: str = "tts-1"
    speed: float = Field(default=1.0, ge=0.25, le=4.0)

class TranscriptionResponse(BaseModel):
    text: str
    duration: Optional[float]
    language: Optional[str]
    task_id: str

class PromptEnhanceRequest(BaseModel):
    prompt: str
    style: Optional[str] = None

class AgentRequest(BaseModel):
    task: str
    tools: List[str] = []
    max_iterations: int = Field(default=5, ge=1, le=10)

# FastAPI 앱 초기화
@asynccontextmanager
async def lifespan(app: FastAPI):
    """앱 시작/종료 시 실행되는 코드"""
    # 시작 시
    global openai_client, vector_store, qa_chain
    
    logger.info("AI API 서버 시작 중...")
    openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Vector Store 초기화
    embeddings = OpenAIEmbeddings()
    persist_directory = "./api_chroma_db"
    Path(persist_directory).mkdir(parents=True, exist_ok=True)
    
    # 기존 벡터 스토어 로드 시도
    try:
        vector_store = Chroma(
            persist_directory=persist_directory,
            embedding_function=embeddings
        )
        logger.info("기존 벡터 스토어 로드 완료")
    except:
        logger.info("새 벡터 스토어 생성")
    
    yield
    
    # 종료 시
    logger.info("AI API 서버 종료 중...")

app = FastAPI(
    title="AI Learning API",
    description="Microsoft AI Learning Project - 통합 AI API 서버",
    version="1.0.0",
    lifespan=lifespan
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 루트 엔드포인트
@app.get("/")
async def root():
    """API 서버 상태 확인"""
    return {
        "status": "active",
        "name": "AI Learning API",
        "version": "1.0.0",
        "endpoints": [
            "/chat",
            "/image/generate",
            "/rag/query",
            "/rag/upload",
            "/tts",
            "/transcribe",
            "/agent/execute"
        ]
    }

# 채팅 엔드포인트
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """ChatGPT 대화 API"""
    try:
        response = openai_client.chat.completions.create(
            model=request.model,
            messages=[
                {"role": "user", "content": request.message}
            ],
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        return ChatResponse(
            response=response.choices[0].message.content,
            message_id=str(uuid.uuid4()),
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 이미지 생성 엔드포인트
@app.post("/image/generate", response_model=ImageGenerationResponse)
async def generate_image(request: ImageGenerationRequest):
    """DALL-E 이미지 생성 API"""
    try:
        response = openai_client.images.generate(
            model=request.model,
            prompt=request.prompt,
            size=request.size,
            quality=request.quality,
            n=request.n,
            style=request.style
        )
        
        images = []
        for image_data in response.data:
            images.append({
                "url": image_data.url,
                "revised_prompt": getattr(image_data, 'revised_prompt', request.prompt)
            })
        
        return ImageGenerationResponse(
            images=images,
            request_id=str(uuid.uuid4()),
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# RAG 쿼리 엔드포인트
@app.post("/rag/query", response_model=RAGQueryResponse)
async def rag_query(request: RAGQueryRequest):
    """RAG 시스템 질의응답 API"""
    global vector_store, qa_chain
    
    if not vector_store:
        raise HTTPException(
            status_code=400,
            detail="벡터 스토어가 초기화되지 않았습니다. 먼저 문서를 업로드하세요."
        )
    
    try:
        # QA 체인 생성
        if not qa_chain:
            llm = ChatOpenAI(temperature=0.3)
            qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type="stuff",
                retriever=vector_store.as_retriever(search_kwargs={"k": request.k}),
                return_source_documents=True
            )
        
        # 쿼리 실행
        result = qa_chain({"query": request.query})
        
        # 소스 문서 정리
        sources = []
        for doc in result.get("source_documents", []):
            sources.append({
                "content": doc.page_content[:200] + "...",
                "metadata": doc.metadata
            })
        
        return RAGQueryResponse(
            answer=result["result"],
            sources=sources,
            query_id=str(uuid.uuid4()),
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 문서 업로드 엔드포인트
@app.post("/rag/upload")
async def upload_document(file: UploadFile = File(...)):
    """RAG 시스템용 문서 업로드 API"""
    global vector_store
    
    try:
        # 임시 파일로 저장
        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(file.filename).suffix) as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_path = tmp_file.name
        
        # 문서 처리 (실제 구현 필요)
        # 여기서는 간단한 예시만 제공
        
        # 임시 파일 삭제
        os.unlink(tmp_path)
        
        return {
            "status": "success",
            "message": f"문서 '{file.filename}' 업로드 완료",
            "document_id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# TTS 엔드포인트
@app.post("/tts")
async def text_to_speech(request: TTSRequest):
    """텍스트를 음성으로 변환하는 API"""
    try:
        response = openai_client.audio.speech.create(
            model=request.model,
            voice=request.voice,
            input=request.text,
            speed=request.speed
        )
        
        # 오디오 데이터를 스트리밍으로 반환
        return StreamingResponse(
            response.iter_bytes(),
            media_type="audio/mpeg",
            headers={
                "Content-Disposition": f"attachment; filename=speech_{uuid.uuid4()}.mp3"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 음성 인식 엔드포인트
@app.post("/transcribe", response_model=TranscriptionResponse)
async def transcribe_audio(
    file: UploadFile = File(...),
    language: Optional[str] = "ko"
):
    """음성을 텍스트로 변환하는 API (Whisper)"""
    try:
        # 임시 파일로 저장
        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(file.filename).suffix) as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_path = tmp_file.name
        
        # Whisper API 호출
        with open(tmp_path, "rb") as audio_file:
            transcript = openai_client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                language=language
            )
        
        # 임시 파일 삭제
        os.unlink(tmp_path)
        
        return TranscriptionResponse(
            text=transcript.text,
            language=language,
            task_id=str(uuid.uuid4()),
            duration=None
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 프롬프트 향상 엔드포인트
@app.post("/enhance-prompt")
async def enhance_prompt(request: PromptEnhanceRequest):
    """프롬프트를 향상시키는 API"""
    try:
        system_prompt = "당신은 프롬프트 엔지니어링 전문가입니다. 사용자의 프롬프트를 더 상세하고 효과적으로 향상시켜주세요."
        
        if request.style:
            system_prompt += f" {request.style} 스타일로 작성해주세요."
        
        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"다음 프롬프트를 향상시켜주세요: {request.prompt}"}
            ],
            temperature=0.8,
            max_tokens=300
        )
        
        return {
            "original": request.prompt,
            "enhanced": response.choices[0].message.content,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 에이전트 실행 엔드포인트
@app.post("/agent/execute")
async def execute_agent(request: AgentRequest):
    """LangChain 에이전트 실행 API"""
    try:
        # 에이전트 실행 로직 (간소화된 버전)
        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": f"당신은 다음 도구를 사용할 수 있는 AI 에이전트입니다: {', '.join(request.tools)}"
                },
                {"role": "user", "content": request.task}
            ],
            temperature=0.3,
            max_tokens=1000
        )
        
        return {
            "task": request.task,
            "result": response.choices[0].message.content,
            "tools_used": request.tools,
            "execution_id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 상태 확인 엔드포인트
@app.get("/health")
async def health_check():
    """서버 상태 확인"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "openai": "connected" if openai_client else "disconnected",
            "vector_store": "initialized" if vector_store else "not initialized",
            "qa_chain": "ready" if qa_chain else "not ready"
        }
    }

# 통계 엔드포인트
@app.get("/stats")
async def get_stats():
    """API 사용 통계"""
    # 실제 구현시 데이터베이스에서 통계 조회
    return {
        "total_requests": 0,
        "endpoints": {
            "/chat": 0,
            "/image/generate": 0,
            "/rag/query": 0,
            "/tts": 0,
            "/transcribe": 0
        },
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    
    # 서버 실행
    uvicorn.run(
        "07_api_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )