import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = "gpt-4o-mini"

def answer_question(document_text: str, question: str) -> str:
    """
    Answers a user question grounded in the provided document text.
    Keeps the response concise and quotes relevant snippets when useful.
    """
    prompt = f"""
You are a helpful legal assistant. Answer the user's question using the document below.
If the answer is uncertain, say so and suggest where to look in the document.

Document:
\"\"\"{document_text}\"\"\"

Question: {question}

Answer:
"""
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return resp.choices[0].message.content.strip()
