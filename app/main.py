
from fastapi import FastAPI, UploadFile
from sentence_transformers import SentenceTransformer
import faiss, tempfile, fitz

app = FastAPI()
model = SentenceTransformer('all-MiniLM-L6-v2')
dim = 384
index = faiss.IndexFlatL2(dim)
docs = []


import os
import tempfile
import fitz  # PyMuPDF

def extract_text(pdf_bytes):
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(pdf_bytes)
            tmp_path = tmp.name

        doc = fitz.open(tmp_path)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text

    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)


@app.post("/ingest")
async def ingest(pdf: UploadFile):
    bytes_data = await pdf.read()
    text = extract_text(bytes_data)
    emb = model.encode([text])
    index.add(emb)
    docs.append(text)
    return {"status": "ingested"}

@app.post("/query")
async def query(q: str):
    if len(docs) == 0:
        return {
            "error": "No documents indexed yet. Please ingest a PDF first."
        }

    q_emb = model.encode([q])
    D, I = index.search(q_emb, 1)

    idx = int(I[0][0])
    if idx < 0 or idx >= len(docs):
        return {
            "error": "No relevant document found."
        }

    return {"answer": docs[idx]}

