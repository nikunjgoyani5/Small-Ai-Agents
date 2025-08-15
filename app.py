import streamlit as st
from utils.transcribe import transcribe_audio
from utils.summarize import summarize_meeting
from utils.pdf import create_summary_pdf
from utils.db import save_summary
from utils.email import send_summary_email
from utils.extract import extract_emails_from_transcript
from datetime import datetime
import tempfile, os
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(page_title="Meeting Summary Agent", layout="wide")
st.title("📋 Meeting Summary Agent")

option = st.radio("Choose input type:", ("Transcript Text", "Audio File"))

# Sidebar options
st.sidebar.header("Options")
save_to_db = st.sidebar.checkbox("Save summaries to DB (Mongo)", value=True)
auto_send_email = st.sidebar.checkbox("Send email automatically", value=False)
show_raw = st.sidebar.checkbox("Show raw model output", value=False)

def process_summary(transcript_text, audio_filename=None):
    with st.spinner("Summarizing..."):
        result = summarize_meeting(transcript_text)
        summary_text = result["raw"]
        cost_usd = result.get("cost_usd", 0.0)
        prompt_tokens = result.get("prompt_tokens", 0)
        completion_tokens = result.get("completion_tokens", 0)

    st.subheader("Meeting Summary")
    st.write(summary_text)
    st.markdown(f"**Estimated cost:** ${cost_usd:.6f} — tokens: prompt {prompt_tokens}, completion {completion_tokens}")

    if show_raw:
        st.subheader("Raw model output")
        st.code(summary_text, language="")

    # Save to DB
    if save_to_db:
        doc = {
            "title": f"Meeting summary {datetime.utcnow().isoformat()}",
            "transcript": transcript_text,
            "summary_text": summary_text,
            "audio_filename": audio_filename,
            "created_at": datetime.utcnow()
        }
        inserted_id = save_summary(doc)
        if inserted_id:
            st.success(f"Saved to DB (id={inserted_id})")
        else:
            st.warning("DB not configured or save failed.")

    # Create PDF
    pdf_bytes = create_summary_pdf("Meeting Summary", summary_text)
    st.download_button("Download summary as PDF", data=pdf_bytes, file_name="meeting_summary.pdf", mime="application/pdf")

    # Extract participant emails
    emails_found = extract_emails_from_transcript(transcript_text)
    recipients_str = ", ".join(emails_found)

    # Email section
    st.subheader("Email summary")
    recipients = st.text_input("Recipient emails (comma separated)", value=recipients_str)
    email_subject = st.text_input("Email subject", value="Meeting summary")
    email_body = st.text_area("Email body (plain text)", value="Find the meeting summary attached.")

    # Send email automatically or on button click
    if auto_send_email:
        if emails_found:
            try:
                send_summary_email(emails_found, email_subject, email_body, pdf_bytes)
                st.success(f"Auto-emailed to {', '.join(emails_found)}")
            except Exception as e:
                st.error(f"Failed to auto-send email: {e}")
    else:
        if st.button("Send email"):
            try:
                send_summary_email([e.strip() for e in recipients.split(",") if e.strip()], email_subject, email_body, pdf_bytes)
                st.success("Email sent")
            except Exception as e:
                st.error(f"Failed to send email: {e}")

if option == "Transcript Text":
    transcript_text = st.text_area("Paste your meeting transcript here", height=300)
    if st.button("Generate Summary"):
        if transcript_text.strip():
            process_summary(transcript_text)
        else:
            st.warning("Please paste a transcript.")

elif option == "Audio File":
    audio_file = st.file_uploader("Upload an audio file", type=["mp3", "wav", "m4a"])
    if st.button("Generate Summary from Audio"):
        if audio_file is not None:
            with st.spinner("Transcribing audio..."):
                temp_path = os.path.join(tempfile.gettempdir(), audio_file.name)
                with open(temp_path, "wb") as f:
                    f.write(audio_file.read())
                transcript = transcribe_audio(temp_path)
            process_summary(transcript, audio_filename=audio_file.name)
        else:
            st.warning("Please upload an audio file.")
