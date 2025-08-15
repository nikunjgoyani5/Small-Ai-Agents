import os
import time
from dotenv import load_dotenv
from typing import Dict
import csv
load_dotenv()

try:
    import tiktoken
except Exception:
    tiktoken = None

# Pricing (USD per 1k tokens). Adjust as needed.
PRICING: Dict[str, Dict[str, float]] = {
    "gpt-4o-mini": {
        "input": 0.15,  # per 1M tokens
        "output": 0.60   # per 1M tokens
    },
    "whisper-1": {"price": 0.006}  # per minute of audio
}

LOG_CSV = os.path.join("logs", "usage_logs.csv")
try:
    os.makedirs("logs")
except FileExistsError:
    pass

def count_tokens_with_tiktoken(text: str, model: str = "gpt-3.5-turbo") -> int:
    """Count tokens using tiktoken or a fallback heuristic."""
    if tiktoken is None:
        return max(1, int(len(text) / 4))
    try:
        enc = tiktoken.encoding_for_model(model)
    except Exception:
        try:
            enc = tiktoken.get_encoding("cl100k_base")
        except Exception:
            return max(1, int(len(text) / 4))
    return len(enc.encode(text))

def estimate_cost(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    """Estimate cost based on model and token counts."""
    model_pricing = PRICING.get(model, {})
    if "price" in model_pricing:
        price = model_pricing["price"]
    elif "input" in model_pricing and "output" in model_pricing:
        price = (prompt_tokens * model_pricing["input"] + completion_tokens * model_pricing["output"]) / 1000.0
    else:
        raise ValueError(f"Model '{model}' not found in pricing")
    return price

def log_usage(entry: Dict[str, str], csv_path: str = LOG_CSV) -> None:
    """Append a usage entry to the CSV log."""
    header = ["timestamp", "model", "prompt_tokens", "completion_tokens", "cost_usd", "note"]
    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        if not os.path.exists(csv_path):
            writer.writeheader()
        writer.writerow({
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "model": entry.get("model"),
            "prompt_tokens": entry.get("prompt_tokens"),
            "completion_tokens": entry.get("completion_tokens"),
            "cost_usd": f"{entry.get('cost_usd', 0.0):.6f}",
            "note": entry.get("note", "")
        })