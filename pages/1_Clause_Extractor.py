import streamlit as st
from utils.pdf_parser import extract_text_from_pdf
from utils.clause_extractor import extract_clauses_with_confidence
from utils.pdf_exporter import clauses_to_pdf_bytes

st.set_page_config(page_title="Clause Extractor", layout="wide")
st.title("📄 Clause Extractor")

# Session defaults
if "document_text" not in st.session_state:
    st.session_state.document_text = None
if "uploaded_file_name" not in st.session_state:
    st.session_state.uploaded_file_name = None
if "extracted_clauses" not in st.session_state:
    st.session_state.extracted_clauses = []

uploaded = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded is not None:
    # Read and parse PDF → store in session (no raw text shown)
    try:
        text = extract_text_from_pdf(uploaded)
        st.session_state.document_text = text
        st.session_state.uploaded_file_name = uploaded.name
        wc = len(text.split())
        st.success(f"✅ Text extracted successfully — {wc:,} words")
    except Exception as e:
        st.error(f"Failed to extract text from PDF: {e}")

st.divider()

# Extract button (only if we have text)
if st.session_state.document_text:
    if st.button("🔍 Extract Clauses"):
        with st.spinner("Analyzing document (chunked) ..."):
            clauses = extract_clauses_with_confidence(st.session_state.document_text)
            st.session_state.extracted_clauses = clauses

# Results
if st.session_state.extracted_clauses:
    st.subheader("📌 Key Clauses with Confidence Scores")
    for c in st.session_state.extracted_clauses:
        st.markdown(f"**{c['clause_type']}**")
        st.write(c["clause_text"])
        try:
            st.progress(max(0, min(int(c["confidence"]), 100)) / 100)
        except Exception:
            st.write(f"Confidence: {c['confidence']}%")

    # Download as PDF
    pdf_bytes = clauses_to_pdf_bytes(
        st.session_state.extracted_clauses,
        title=st.session_state.uploaded_file_name or "Extracted Clauses"
    )
    st.download_button(
        label="📥 Download Clauses as PDF",
        data=pdf_bytes,
        file_name="contract_clauses.pdf",
        mime="application/pdf"
    )
elif st.session_state.document_text:
    st.info("Click **Extract Clauses** to analyze the document.")
