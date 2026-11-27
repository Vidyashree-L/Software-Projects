import streamlit as st
from pathlib import Path
from tempfile import NamedTemporaryFile
from document_assistant import DocumentAssistant

st.set_page_config(page_title="AI Document Assistant", page_icon="📚", layout="wide")
st.title("📚 AI-Powered Intelligent Document Assistant")
st.caption("Upload documents, ask questions, and get answers grounded in your files.")

with st.sidebar:
    st.header("Configuration")
    provider = st.selectbox("LLM provider", ["Gemini", "OpenAI"])
    model = st.text_input("Model name", value="gemini-2.5-flash" if provider == "Gemini" else "gpt-4o-mini")
    st.caption("Set GOOGLE_API_KEY or OPENAI_API_KEY in your .env file.")
    if st.button("Clear document index"):
        st.session_state.pop("assistant", None)
        st.session_state.pop("indexed_files", None)
        st.success("Session index cleared.")

if "assistant" not in st.session_state:
    st.session_state.assistant = DocumentAssistant(provider=provider, model=model)

assistant = st.session_state.assistant
uploads = st.file_uploader(
    "Upload PDF, DOCX, or TXT files",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if uploads:
    if st.button("Process documents", type="primary"):
        with st.spinner("Reading, splitting, embedding, and indexing documents..."):
            try:
                paths = []
                for upload in uploads:
                    suffix = Path(upload.name).suffix
                    with NamedTemporaryFile(delete=False, suffix=suffix) as temp:
                        temp.write(upload.getvalue())
                        paths.append((temp.name, upload.name))
                count = assistant.add_documents(paths)
                st.session_state.indexed_files = [name for _, name in paths]
                for temp_path, _ in paths:
                    Path(temp_path).unlink(missing_ok=True)
                st.success(f"Indexed {count} text chunks from {len(uploads)} file(s).")
            except Exception as exc:
                st.error(f"Could not process documents: {exc}")

if st.session_state.get("indexed_files"):
    st.info("Indexed files: " + ", ".join(st.session_state.indexed_files))

question = st.text_input("Ask a question about your uploaded documents")
if st.button("Get answer") or (question and st.session_state.get("auto_submit")):
    if not question.strip():
        st.warning("Enter a question first.")
    elif assistant.vector_store is None:
        st.warning("Upload and process at least one document first.")
    else:
        with st.spinner("Searching documents and generating an answer..."):
            try:
                result = assistant.ask(question)
                st.subheader("Answer")
                st.write(result["answer"])
                st.subheader("Sources")
                for source in result["sources"]:
                    st.write(f"- {source}")
            except Exception as exc:
                st.error(f"Unable to answer: {exc}")
