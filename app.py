import streamlit as st
from rag_engine import load_pdf, chunk_text, build_vectorstore, ask_question
import tempfile
import os

# ─────────────────────────────────────────
# Page config
# ─────────────────────────────────────────
st.set_page_config(
    page_title="FinDoc QA",
    page_icon="📄",
    layout="wide"
)

# ─────────────────────────────────────────
# Header
# ─────────────────────────────────────────
st.title("📄 FinDoc QA")
st.markdown("**Upload a financial PDF and ask questions about it in plain English.**")
st.divider()

# ─────────────────────────────────────────
# Layout — two columns
# ─────────────────────────────────────────
left_col, right_col = st.columns([1, 2])

# ─────────────────────────────────────────
# Left column — PDF upload
# ─────────────────────────────────────────
with left_col:
    st.subheader("Upload PDF")
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type="pdf",
        help="Upload any financial PDF — annual report, loan document, balance sheet"
    )

    if uploaded_file is not None:
        with st.spinner("Reading and indexing your PDF..."):
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(uploaded_file.read())
                tmp_path = tmp.name

            # Run the RAG pipeline
            text = load_pdf(tmp_path)
            chunks = chunk_text(text)
            vectorstore = build_vectorstore(chunks)

            # Clean up temp file
            os.unlink(tmp_path)

            # Save vectorstore to session so it persists
            st.session_state.vectorstore = vectorstore
            st.session_state.filename = uploaded_file.name

        st.success(f"✅ Indexed: {uploaded_file.name}")
        st.info(f"📦 {len(chunks)} chunks created and stored in FAISS")

# ─────────────────────────────────────────
# Right column — Q&A chat
# ─────────────────────────────────────────
with right_col:
    st.subheader("Ask a Question")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Show chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Question input
    question = st.chat_input("Ask anything about your PDF...")

    if question:
        if "vectorstore" not in st.session_state:
            st.warning("Please upload a PDF first.")
        else:
            # Show user question
            st.session_state.messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.markdown(question)

            # Get answer
            with st.chat_message("assistant"):
                with st.spinner("Searching document..."):
                    context = ask_question(st.session_state.vectorstore, question)
                    answer = f"Here's what I found in the document:\n\n{context}"
                    st.markdown(answer)

            st.session_state.messages.append({"role": "assistant", "content": answer})