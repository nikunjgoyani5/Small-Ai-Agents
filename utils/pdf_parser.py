import fitz  # PyMuPDF

def extract_text_from_pdf(uploaded_file) -> str:
    """
    Reads a Streamlit UploadedFile (or file-like) and returns full text.
    We don't display the raw text in UI; we just store it in session.
    """
    uploaded_file.seek(0)
    data = uploaded_file.read()
    doc = fitz.open(stream=data, filetype="pdf")
    parts = []
    for page in doc:
        parts.append(page.get_text("text"))
    text = "\n".join(parts).strip()
    return text
