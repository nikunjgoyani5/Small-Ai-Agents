# utils/summarize.py
from openai import OpenAI
import os
from dotenv import load_dotenv

from utils.costs import count_tokens_with_tiktoken, estimate_cost, log_usage

# Load environment variables
load_dotenv()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-4o-mini"
TEMPERATURE = 0.2

def summarize_meeting(transcript_text, note="summarize_meeting"):
    prompt = f"""
You are a meeting summarization assistant.
Read the meeting transcript below and create a JSON-like output (not strict JSON, plain text okay)
with 3 sections:
1) Key Points - bullet list
2) Decisions Made - bullet list
3) Action Items - bullet list, include responsible person if mentioned

Also add a short 1-line Subject line at the top.

Transcript:
{transcript_text}
"""

    # Call the new chat completion API
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=TEMPERATURE,
        max_tokens=1500
    )

    # Extract usage data (if available)
    usage = getattr(response, "usage", None)
    if usage:
        prompt_tokens = usage.prompt_tokens
        completion_tokens = usage.completion_tokens
    else:
        # Fallback to estimating tokens
        prompt_tokens = count_tokens_with_tiktoken(prompt, model=MODEL)
        completion_tokens = count_tokens_with_tiktoken(
            response.choices[0].message.content,
            model=MODEL
        )

    # Calculate cost
    cost = estimate_cost(MODEL, prompt_tokens, completion_tokens)

    # Log usage
    log_usage({
        "model": MODEL,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "cost_usd": cost,
        "note": note
    })

    result_text = response.choices[0].message.content.strip()
    return {
        "raw": result_text,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "cost_usd": cost
    }
