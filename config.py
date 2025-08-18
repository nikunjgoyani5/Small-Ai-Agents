#!/usr/bin/env python3
"""
Configuration file for Email Reply Draft Agent
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPEN_AI_API_KEY = s")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

# Model Configuration
DEFAULT_MODEL = "OpenAI GPT-3.5 (API)"
FALLBACK_MODEL = "Flan-T5 (Local)"

# Tone Options
AVAILABLE_TONES = ["professional", "casual", "formal", "friendly", "urgent"]

# Generation Parameters
MAX_TOKENS = 400
TEMPERATURE = 0.7

# File Paths
CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"

def check_openai_config():
    """Check if OpenAI is properly configured"""
    if not OPENAI_API_KEY:
        return False, "OpenAI API key not found. Please set OPENAI_API_KEY in your environment variables."
    return True, "OpenAI API key configured successfully."

def get_model_status():
    """Get the status of available models"""
    openai_available, openai_message = check_openai_config()
    
    status = {
        "OpenAI GPT-3.5 (API)": {
            "available": openai_available,
            "message": openai_message,
            "recommended": True
        },
        "Flan-T5 (Local)": {
            "available": True,
            "message": "Local model available (offline)",
            "recommended": False
        }
    }
    
    return status
