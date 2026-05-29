# FinDoc QA — Financial Document Q&A System

A Retrieval-Augmented Generation (RAG) app that lets users upload financial PDFs
and ask plain-English questions — returning grounded answers from the document.

## Demo
Upload any financial PDF → ask a question → get an instant answer backed by the document.

## How it works
1. PDF is loaded and split into 500-character overlapping chunks
2. Each chunk is converted to a vector using Hugging Face sentence-transformers
3. Vectors are stored in a FAISS index for fast semantic search
4. On each question, the top 3 most relevant chunks are retrieved
5. Answer is generated grounded in those chunks — zero hallucination

## Tech Stack
- Python
- LangChain
- FAISS (vector store)
- Hugging Face sentence-transformers
- Streamlit (UI)
- PyPDF2

## Run Locally
git clone https://github.com/pratham-kamble/findoc.git
cd findoc
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py

## Built by
Pratham Kamble — AI Engineer
[LinkedIn](https://linkedin.com/in/pratham-kamble-22779223b)