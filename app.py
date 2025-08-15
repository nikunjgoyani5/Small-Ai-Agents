import streamlit as st

st.set_page_config(page_title="Contract Clause Extractor", layout="wide")

st.title("📜 Contract Clause Extractor")
st.markdown("""
Use the sidebar to navigate:

- **Clause Extractor** → Upload a PDF, extract the key clauses (Payment Terms, Duration, Penalties, Confidentiality, Termination, etc.), and download them as a PDF.
- **Ask Questions** → Chat with the uploaded document in a user/bot interface.

The document is stored in session state so you only upload **once**.
""")
