# utils/db.py
import os
from dotenv import load_dotenv
load_dotenv()
from pymongo import MongoClient
MONGO_URI = os.getenv("MONGO_URI")

client = None
db = None
if MONGO_URI:
    client = MongoClient(MONGO_URI)
    db = client.get_default_database('MeetingAgent')  # uses DB name from URI; otherwise change to specific DB

summaries_collection = db["data"] if db is not None else None

def save_summary(summary_doc: dict, to_mongo=True):
    """
    summary_doc example:
    {
      "title": "...",
      "transcript": "...",
      "summary_text": "...",
      "key_points": [...],
      "decisions": [...],
      "action_items": [...],
      "participants": [...],
      "created_at": datetime.utcnow()
    }
    """
    if to_mongo and summaries_collection is not None:
        res = summaries_collection.insert_one(summary_doc)
        return str(res.inserted_id)
    return None

