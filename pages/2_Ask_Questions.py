import streamlit as st
from utils.question_answer import answer_question

st.set_page_config(page_title="Ask Questions", layout="wide")
st.title("💬 Ask Questions About the Document")

# Require a document first
if "document_text" not in st.session_state or not st.session_state.document_text:
    st.warning("Please upload a PDF in **Clause Extractor** first.")
    st.stop()

# Header info
file_name = st.session_state.get("uploaded_file_name", "Document")
wc = len(st.session_state.document_text.split())
st.markdown(f"**📂 File:** `{file_name}`  ·  **Words:** {wc:,}")

# Chat history state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if question := st.chat_input("Type your question here..."):
    st.session_state.chat_history.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = answer_question(st.session_state.document_text, question)
            except Exception as e:
                answer = f"Sorry, I hit an error answering that: {e}"
        st.markdown(answer)

    st.session_state.chat_history.append({"role": "assistant", "content": answer})
