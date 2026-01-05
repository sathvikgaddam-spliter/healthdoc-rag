
# HealthDoc RAG - Simplified Version with Streamlit

## Features
- FastAPI backend
- PDF ingestion + text extraction
- Embeddings via SentenceTransformers
- FAISS retrieval
- Streamlit UI (local HTTP)

## Run Backend
```
pip install fastapi uvicorn sentence-transformers faiss-cpu pymupdf
uvicorn app.main:app --reload
```

## Run Streamlit App
```
pip install streamlit requests
streamlit run streamlit_app/app.py
```

## Workflow
1. Start FastAPI
2. Open Streamlit UI
3. Upload PDF → Ingest
4. Ask questions
