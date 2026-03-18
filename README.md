# 📄 RAG PDF App

Application RAG (Retrieval-Augmented Generation) pour poser des questions sur vos PDFs.

## Stack technique
- **Embeddings** : `sentence-transformers` (all-MiniLM-L6-v2) — local & gratuit
- **Vector store** : `FAISS` (Facebook AI Similarity Search)
- **LLM** : Mistral via `Groq` API (gratuit)
- **Extraction PDF** : `PyMuPDF`
- **Interface** : `Streamlit`

## Architecture RAG
PDF → Chunks → Embeddings → FAISS Index
                                ↓
Query → Embedding → Similarité cosine → Top-K chunks → LLM → Réponse

## Installation
pip install -r requirements.txt
cp .env.example .env
streamlit run streamlit_app.py