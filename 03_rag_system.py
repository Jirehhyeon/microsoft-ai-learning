"""
Microsoft AI Learning - RAG (Retrieval Augmented Generation) System
문서 기반 질의응답 시스템 구현
"""

import os
import streamlit as st
from dotenv import load_dotenv
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader,
    UnstructuredMarkdownLoader
)
import tempfile
import shutil
from pathlib import Path
from typing import List, Dict, Optional
import json
from datetime import datetime

# 환경 변수 로드
load_dotenv()

class RAGSystem:
    """RAG 시스템 클래스"""
    
    def __init__(self, persist_directory: str = "./chroma_db"):
        """RAG 시스템 초기화"""
        self.persist_directory = persist_directory
        self.embeddings = OpenAIEmbeddings()
        self.llm = ChatOpenAI(temperature=0.3, model="gpt-3.5-turbo")
        self.vectorstore = None
        self.qa_chain = None
        self.documents = []
        
        # 벡터 DB 디렉토리 생성
        Path(persist_directory).mkdir(parents=True, exist_ok=True)
    
    def load_document(self, file_path: str) -> List:
        """문서 로드"""
        file_extension = Path(file_path).suffix.lower()
        
        try:
            if file_extension == '.pdf':
                loader = PyPDFLoader(file_path)
            elif file_extension == '.txt':
                loader = TextLoader(file_path, encoding='utf-8')
            elif file_extension in ['.docx', '.doc']:
                loader = UnstructuredWordDocumentLoader(file_path)
            elif file_extension == '.md':
                loader = UnstructuredMarkdownLoader(file_path)
            else:
                raise ValueError(f"지원하지 않는 파일 형식: {file_extension}")
            
            documents = loader.load()
            return documents
        except Exception as e:
            st.error(f"문서 로드 실패: {str(e)}")
            return []
    
    def process_documents(self, documents: List) -> None:
        """문서 처리 및 벡터화"""
        # 텍스트 분할
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        chunks = text_splitter.split_documents(documents)
        
        # 벡터 저장소 생성 또는 업데이트
        if self.vectorstore is None:
            self.vectorstore = Chroma.from_documents(
                documents=chunks,
                embedding=self.embeddings,
                persist_directory=self.persist_directory
            )
        else:
            self.vectorstore.add_documents(chunks)
        
        # 영구 저장
        self.vectorstore.persist()
        
        # QA 체인 설정
        self.setup_qa_chain()
        
        return len(chunks)
    
    def setup_qa_chain(self) -> None:
        """QA 체인 설정"""
        if self.vectorstore is None:
            return
        
        # 프롬프트 템플릿
        template = """
        주어진 컨텍스트를 바탕으로 질문에 답변해주세요.
        답변할 수 없는 경우, "제공된 문서에서 해당 정보를 찾을 수 없습니다"라고 답변하세요.
        
        컨텍스트: {context}
        
        질문: {question}
        
        답변:
        """
        
        prompt = PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )
        
        # QA 체인 생성
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(
                search_kwargs={"k": 3}
            ),
            chain_type_kwargs={"prompt": prompt},
            return_source_documents=True
        )
    
    def query(self, question: str) -> Dict:
        """질문 처리"""
        if self.qa_chain is None:
            return {
                "answer": "문서를 먼저 업로드해주세요.",
                "sources": []
            }
        
        try:
            result = self.qa_chain({"query": question})
            
            # 출처 문서 정리
            sources = []
            for doc in result.get("source_documents", []):
                sources.append({
                    "content": doc.page_content[:200] + "...",
                    "metadata": doc.metadata
                })
            
            return {
                "answer": result["result"],
                "sources": sources
            }
        except Exception as e:
            return {
                "answer": f"오류 발생: {str(e)}",
                "sources": []
            }
    
    def clear_database(self) -> None:
        """벡터 데이터베이스 초기화"""
        if os.path.exists(self.persist_directory):
            shutil.rmtree(self.persist_directory)
        Path(self.persist_directory).mkdir(parents=True, exist_ok=True)
        self.vectorstore = None
        self.qa_chain = None
        self.documents = []


def main():
    """Streamlit 메인 앱"""
    st.set_page_config(
        page_title="RAG System",
        page_icon="📚",
        layout="wide"
    )
    
    st.title("📚 RAG System - 문서 기반 AI 질의응답")
    st.markdown("문서를 업로드하고 AI에게 질문하세요!")
    
    # 세션 상태 초기화
    if "rag_system" not in st.session_state:
        st.session_state.rag_system = RAGSystem()
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    # 사이드바 - 문서 관리
    with st.sidebar:
        st.header("📄 문서 관리")
        
        # 파일 업로드
        uploaded_files = st.file_uploader(
            "문서 업로드",
            type=['pdf', 'txt', 'docx', 'doc', 'md'],
            accept_multiple_files=True,
            help="PDF, TXT, Word, Markdown 파일 지원"
        )
        
        if uploaded_files:
            if st.button("📥 문서 처리", use_container_width=True):
                with st.spinner("문서 처리 중..."):
                    total_chunks = 0
                    
                    for uploaded_file in uploaded_files:
                        # 임시 파일로 저장
                        with tempfile.NamedTemporaryFile(
                            delete=False,
                            suffix=Path(uploaded_file.name).suffix
                        ) as tmp_file:
                            tmp_file.write(uploaded_file.getbuffer())
                            tmp_path = tmp_file.name
                        
                        # 문서 로드 및 처리
                        documents = st.session_state.rag_system.load_document(tmp_path)
                        if documents:
                            chunks = st.session_state.rag_system.process_documents(documents)
                            total_chunks += chunks
                            st.success(f"✅ {uploaded_file.name} 처리 완료 ({chunks} 청크)")
                        
                        # 임시 파일 삭제
                        os.unlink(tmp_path)
                    
                    if total_chunks > 0:
                        st.success(f"총 {total_chunks}개 청크 생성 완료!")
        
        st.divider()
        
        # 데이터베이스 관리
        st.header("🗄️ 데이터베이스")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ DB 초기화", use_container_width=True):
                st.session_state.rag_system.clear_database()
                st.session_state.chat_history = []
                st.success("데이터베이스 초기화 완료!")
                st.rerun()
        
        with col2:
            if st.button("💾 기록 저장", use_container_width=True):
                if st.session_state.chat_history:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"rag_history_{timestamp}.json"
                    with open(filename, "w", encoding="utf-8") as f:
                        json.dump(st.session_state.chat_history, f, ensure_ascii=False, indent=2)
                    st.success(f"저장됨: {filename}")
        
        # 통계
        st.divider()
        st.header("📊 통계")
        st.metric("질문 수", len(st.session_state.chat_history))
        
        if st.session_state.rag_system.vectorstore:
            st.info("✅ 벡터 DB 활성화")
        else:
            st.warning("⚠️ 문서를 업로드해주세요")
    
    # 메인 영역 - 채팅
    st.header("💬 질의응답")
    
    # 채팅 기록 표시
    for item in st.session_state.chat_history:
        with st.chat_message("user"):
            st.write(item["question"])
        
        with st.chat_message("assistant"):
            st.write(item["answer"])
            
            # 출처 표시
            if item.get("sources"):
                with st.expander("📎 출처 보기"):
                    for i, source in enumerate(item["sources"], 1):
                        st.caption(f"**출처 {i}:**")
                        st.text(source["content"])
                        if source.get("metadata"):
                            st.json(source["metadata"])
    
    # 질문 입력
    if question := st.chat_input("질문을 입력하세요..."):
        # 사용자 메시지 표시
        with st.chat_message("user"):
            st.write(question)
        
        # AI 응답 생성
        with st.chat_message("assistant"):
            with st.spinner("답변 생성 중..."):
                result = st.session_state.rag_system.query(question)
                st.write(result["answer"])
                
                # 출처 표시
                if result["sources"]:
                    with st.expander("📎 출처 보기"):
                        for i, source in enumerate(result["sources"], 1):
                            st.caption(f"**출처 {i}:**")
                            st.text(source["content"])
                            if source.get("metadata"):
                                st.json(source["metadata"])
        
        # 기록 저장
        st.session_state.chat_history.append({
            "question": question,
            "answer": result["answer"],
            "sources": result["sources"],
            "timestamp": datetime.now().isoformat()
        })
    
    # 팁 표시
    with st.expander("💡 사용 팁"):
        st.markdown("""
        ### RAG 시스템 사용법
        
        1. **문서 업로드**: 사이드바에서 PDF, Word, TXT 파일 업로드
        2. **문서 처리**: '문서 처리' 버튼 클릭
        3. **질문하기**: 채팅창에 질문 입력
        4. **출처 확인**: 답변 아래 '출처 보기'에서 확인
        
        ### 지원 파일 형식
        - PDF (.pdf)
        - Text (.txt)
        - Word (.docx, .doc)
        - Markdown (.md)
        
        ### 최적 사용법
        - 관련 문서를 모두 업로드한 후 질문
        - 구체적인 질문이 더 정확한 답변 생성
        - 여러 문서를 함께 업로드하면 종합적인 답변 가능
        """)


if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        st.error("⚠️ OPENAI_API_KEY 환경 변수를 설정해주세요!")
        st.stop()
    
    main()