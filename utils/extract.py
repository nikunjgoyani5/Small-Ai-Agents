# utils/extract.py
import re

def extract_emails_from_transcript(transcript_text):
    """
    Extracts email addresses from the 'Participants' section before 'Transcript:'.
    """
    # Focus only before the "Transcript:" marker
    header_part = transcript_text.split("Transcript:", 1)[0]
    emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', header_part)
    # Remove duplicates while preserving order
    seen = set()
    unique_emails = [e for e in emails if not (e in seen or seen.add(e))]
    return unique_emails
