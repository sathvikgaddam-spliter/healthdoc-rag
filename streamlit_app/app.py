
import streamlit as st
import requests

st.title("📘 HealthDoc RAG - Local Demo")
backend_url = "http://localhost:8000"

st.sidebar.header("Upload PDF")
pdf_file = st.sidebar.file_uploader("Choose a PDF", type=["pdf"])

if st.sidebar.button("Ingest PDF"):
    if pdf_file:
        files = {"pdf": (pdf_file.name, pdf_file.getvalue(), "application/pdf")}
        res = requests.post(f"{backend_url}/ingest", files=files)
        st.sidebar.success("PDF ingested successfully!")
    else:
        st.sidebar.error("Please upload a PDF first.")

st.header("🔍 Query the Knowledge Base")
query = st.text_input("Enter your question")

if st.button("Ask"):
    if query.strip():
        try:
            res = requests.post(f"{backend_url}/query", params={"q": query})
            data = res.json()

            if "answer" in data:
                st.subheader("Answer:")
                st.write(data["answer"])
            elif "error" in data:
                st.error(data["error"])
            else:
                st.error("Unexpected response from backend.")

        except requests.exceptions.ConnectionError:
            st.error("❌ Backend not running. Start FastAPI first.")

