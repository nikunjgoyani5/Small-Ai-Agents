# utils/transcribe.py
import openai
import os
from dotenv import load_dotenv
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

from utils.costs import log_usage, estimate_cost

WHISPER_MODEL = "whisper-1"

def transcribe_audio(file_path):
    with open(file_path, "rb") as audio_file:
        transcript = openai.Audio.transcribe(WHISPER_MODEL, audio_file)
    # API might not include token usage for audio; we log a note
    log_usage({
        "model": WHISPER_MODEL,
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "cost_usd": 0.0,
        "note": f"transcription saved for {os.path.basename(file_path)}"
    })
    return transcript["text"] if isinstance(transcript, dict) else transcript.text
