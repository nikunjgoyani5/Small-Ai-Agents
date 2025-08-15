import os
import json
import re
from typing import List, Dict
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-4o-mini"
MAX_CHARS = 12000  # keep each chunk within a safe size

def _chunk_text(text: str, max_chars: int = MAX_CHARS) -> List[str]:
    chunks = []
    remaining = text
    while len(remaining) > max_chars:
        split_at = remaining.rfind("\n", 0, max_chars)
        if split_at == -1:
            split_at = max_chars
        chunks.append(remaining[:split_at])
        remaining = remaining[split_at:]
    chunks.append(remaining)
    return chunks

def _parse_json_array(raw: str) -> List[Dict]:
    """
    Try to extract and parse a JSON array from the model output.
    Returns [] if parsing fails.
    """
    raw = raw.strip()
    # If it's already a JSON array
    if raw.startswith("[") and raw.endswith("]"):
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            pass

    # Otherwise try to find the first array in the text
    m = re.search(r"\[.*\]", raw, flags=re.DOTALL)
    if not m:
        return []
    try:
        return json.loads(m.group())
    except json.JSONDecodeError:
        return []

def _normalize_clause(item: Dict) -> Dict:
    ct = (item.get("clause_type") or "Other").strip()
    txt = (item.get("clause_text") or "").strip()
    conf = item.get("confidence", 0)
    try:
        conf = int(round(float(conf)))
    except Exception:
        conf = 0
    # bound 0-100
    conf = max(0, min(conf, 100))
    return {"clause_type": ct, "clause_text": txt, "confidence": conf}

def _dedupe_keep_best(clauses: List[Dict]) -> List[Dict]:
    best = {}
    for c in clauses:
        key = c["clause_type"].lower()
        if key not in best or c["confidence"] > best[key]["confidence"]:
            best[key] = c
    # keep a stable order (common clause types first)
    priority = ["Payment Terms", "Duration", "Penalties", "Confidentiality", "Termination"]
    ordered = []
    # put known types (if present) in priority order
    for p in priority:
        k = p.lower()
        if k in best:
            ordered.append(best.pop(k))
    # then add the rest
    ordered.extend(best.values())
    return ordered

def extract_clauses_with_confidence(full_text: str) -> List[Dict]:
    """
    Chunk the document, ask the model for clauses per chunk,
    parse and merge results, dedupe by clause_type (keep highest confidence).
    """
    chunks = _chunk_text(full_text, MAX_CHARS)
    collected: List[Dict] = []

    base_instructions = """
You are a legal assistant. From the given contract text, extract key clauses:

- Payment Terms
- Duration
- Penalties
- Confidentiality
- Termination
- Any other important clauses relevant to obligations, IP, governing law, liability, warranties, dispute resolution, etc.

For each clause, return a JSON object with:
- "clause_type": a short category string (e.g., "Payment Terms")
- "clause_text": the exact clause text or the most representative sentence(s)
- "confidence": an integer 0–100 for how certain you are

Return ONLY a JSON array. No commentary, no preface.
Example:
[
  {"clause_type":"Payment Terms","clause_text":"...","confidence":95},
  {"clause_type":"Duration","clause_text":"...","confidence":88}
]
""".strip()

    for i, chunk in enumerate(chunks, start=1):
        prompt = f"{base_instructions}\n\nContract Text (Part {i} of {len(chunks)}):\n{chunk}"
        try:
            resp = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )
            raw = resp.choices[0].message.content.strip()
            parsed = _parse_json_array(raw)
            for it in parsed:
                collected.append(_normalize_clause(it))
        except Exception as e:
            # Continue other chunks even if one fails
            print(f"[extract_clauses] chunk {i} error: {e}")

    if not collected:
        return []

    return _dedupe_keep_best(collected)
