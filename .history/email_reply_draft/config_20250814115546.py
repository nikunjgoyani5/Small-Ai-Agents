#!/usr/bin/env python3
"""
Configuration file for the Email Reply Draft Agent
Customize various settings here without modifying the main code.
"""

# AI Model Configuration
MODEL_CONFIG = {
    "flan_t5_model": "google/flan-t5-base",  # Can be: base, large, xl
    "max_length": 200,
    "num_beams": 4,
    "temperature": 0.7,
    "do_sample": True,
    "early_stopping": True,
    "fallback_to_openai": True
}

# OpenAI Configuration (Optional)
OPENAI_CONFIG = {
    "model": "gpt-3.5-turbo",
    "max_tokens": 300,
    "temperature": 0.7,
    "api_key_env_var": "OPENAI_API_KEY"
}

# Email Reply Generation Settings
REPLY_CONFIG = {
    "default_tone": "professional",
    "max_variations": 3,
    "include_signature": True,
    "auto_detect_tone": True,
    "context_enhancement": True
}

# Tone Analysis Configuration
TONE_ANALYSIS_CONFIG = {
    "formal_keywords": [
        'regards', 'sincerely', 'respectfully', 'thank you', 'appreciate', 
        'please', 'kindly', 'would you', 'could you', 'may i'
    ],
    "casual_keywords": [
        'hey', 'hi', 'thanks', 'cool', 'awesome', 'great', 'nice', 
        'sure', 'okay', 'got it', 'no problem'
    ],
    "urgent_keywords": [
        'urgent', 'asap', 'immediately', 'deadline', 'important', 
        'critical', 'emergency', 'rush', 'priority', 'time-sensitive'
    ],
    "friendly_keywords": [
        'warm', 'welcome', 'pleasure', 'delighted', 'excited', 
        'happy', 'glad', 'wonderful', 'fantastic', 'amazing'
    ]
}

# Email Reply Templates by Tone
REPLY_TEMPLATES = {
    "professional": {
        "greetings": [
            "Dear Team,",
            "Hello,",
            "Hi there,",
            "Good morning,",
            "Good afternoon,"
        ],
        "closings": [
            "Best regards,",
            "Sincerely,",
            "Kind regards,",
            "Yours truly,",
            "Respectfully,"
        ]
    },
    "casual": {
        "greetings": [
            "Hey!",
            "Hi,",
            "Hello!",
            "Hi there,",
            "Hey there,"
        ],
        "closings": [
            "Thanks!",
            "Best,",
            "Cheers,",
            "Take care,",
            "See you,"
        ]
    },
    "formal": {
        "greetings": [
            "Dear [Recipient Name],",
            "To Whom It May Concern,",
            "Dear Sir/Madam,",
            "Esteemed [Recipient Name],",
            "Respected [Recipient Name],"
        ],
        "closings": [
            "Respectfully yours,",
            "Sincerely,",
            "Yours truly,",
            "Most respectfully,",
            "Faithfully yours,"
        ]
    },
    "friendly": {
        "greetings": [
            "Hi [Name]!",
            "Hello there!",
            "Hey [Name]!",
            "Good to hear from you!",
            "Hi [Name],"
        ],
        "closings": [
            "Warm regards,",
            "Best wishes,",
            "Take care,",
            "Looking forward to hearing from you,",
            "All the best,"
        ]
    },
    "urgent": {
        "greetings": [
            "Hi Team,",
            "Hello,",
            "Attention:",
            "Important:",
            "Urgent:"
        ],
        "closings": [
            "Please respond ASAP,",
            "Urgently awaiting your reply,",
            "Time is of the essence,",
            "Please prioritize this,",
            "Immediate attention required,"
        ]
    }
}

# Gmail API Configuration
GMAIL_CONFIG = {
    "scopes": [
        'https://www.googleapis.com/auth/gmail.readonly',
        'https://www.googleapis.com/auth/gmail.send',
        'https://www.googleapis.com/auth/gmail.modify'
    ],
    "credentials_file": "credentials.json",
    "token_file": "token.json",
    "max_results": 20,
    "default_query": "is:unread"
}

# UI Configuration
UI_CONFIG = {
    "page_title": "📧 Email Reply Draft Agent",
    "page_icon": "📧",
    "layout": "wide",
    "sidebar_title": "⚙️ Configuration",
    "main_title": "Generate professional email replies using AI-powered Flan-T5 model!"
}

# Export Configuration
EXPORT_CONFIG = {
    "default_format": "txt",
    "supported_formats": ["txt", "json", "docx"],
    "include_metadata": True,
    "auto_save": False,
    "filename_prefix": "email_reply_draft"
}

# Performance Configuration
PERFORMANCE_CONFIG = {
    "enable_caching": True,
    "cache_ttl": 3600,  # Cache time-to-live in seconds
    "model_preloading": True,
    "batch_processing": False
}

# Email Context Enhancement
CONTEXT_ENHANCEMENT_CONFIG = {
    "business_scenarios": [
        "customer_inquiry",
        "meeting_request", 
        "project_update",
        "deadline_extension",
        "collaboration_proposal",
        "feedback_request",
        "invoice_payment",
        "service_complaint",
        "partnership_opportunity",
        "job_application"
    ],
    "response_styles": [
        "concise",
        "detailed",
        "empathetic",
        "action_oriented",
        "collaborative",
        "authoritative"
    ]
}

# Custom Reply Prompts
CUSTOM_PROMPTS = {
    "default": """
    Task: Generate a professional email reply
    Incoming Email: {incoming_email}
    Tone: {tone}
    Context: {context}
    
    Generate a professional, courteous, and appropriate email reply:
    """,
    
    "customer_service": """
    Task: Generate a customer service email reply
    Incoming Email: {incoming_email}
    Tone: {tone}
    Context: {context}
    
    Generate a helpful, professional, and solution-oriented customer service reply:
    """,
    
    "meeting_scheduling": """
    Task: Generate a meeting scheduling email reply
    Incoming Email: {incoming_email}
    Tone: {tone}
    Context: {context}
    
    Generate a clear, professional reply for meeting scheduling:
    """,
    
    "project_update": """
    Task: Generate a project update email reply
    Incoming Email: {incoming_email}
    Tone: {tone}
    Context: {context}
    
    Generate a detailed, professional project update reply:
    """
}

# Email Signature Templates
SIGNATURE_TEMPLATES = {
    "professional": [
        "[Your Name]\n[Your Title]\n[Company Name]\n[Phone] | [Email]",
        "Best regards,\n[Your Name]\n[Your Title]\n[Company Name]",
        "Sincerely,\n[Your Name]\n[Your Title]\n[Company Name]"
    ],
    "casual": [
        "Thanks!\n[Your Name]\n[Your Title]",
        "Best,\n[Your Name]\n[Your Title]",
        "Cheers,\n[Your Name]\n[Your Title]"
    ],
    "formal": [
        "Respectfully yours,\n[Your Name]\n[Your Title]\n[Company Name]",
        "Yours truly,\n[Your Name]\n[Your Title]\n[Company Name]",
        "Most respectfully,\n[Your Name]\n[Your Title]\n[Company Name]"
    ]
}

# Language Support (for future expansion)
LANGUAGE_CONFIG = {
    "default_language": "en",
    "supported_languages": ["en"],
    "translation_enabled": False,
    "auto_detect_language": False
}

# Customization Functions
def get_reply_template(tone, template_type="greetings"):
    """Get reply template for a specific tone and type"""
    if tone in REPLY_TEMPLATES and template_type in REPLY_TEMPLATES[tone]:
        return REPLY_TEMPLATES[tone][template_type]
    return REPLY_TEMPLATES["professional"]["greetings"]

def get_custom_prompt(prompt_type="default"):
    """Get custom prompt for specific use case"""
    return CUSTOM_PROMPTS.get(prompt_type, CUSTOM_PROMPTS["default"])

def get_signature_template(tone):
    """Get signature template for a specific tone"""
    return SIGNATURE_TEMPLATES.get(tone, SIGNATURE_TEMPLATES["professional"])

def update_model_config(**kwargs):
    """Update model configuration"""
    MODEL_CONFIG.update(kwargs)

def update_reply_config(**kwargs):
    """Update reply configuration"""
    REPLY_CONFIG.update(kwargs)

def add_custom_tone(name, keywords):
    """Add a custom tone with keywords"""
    if isinstance(keywords, list) and len(keywords) > 0:
        TONE_ANALYSIS_CONFIG[f"{name}_keywords"] = keywords
        return True
    return False

def add_custom_prompt(name, prompt):
    """Add a custom prompt template"""
    if isinstance(prompt, str) and prompt.strip():
        CUSTOM_PROMPTS[name] = prompt
        return True
    return False
