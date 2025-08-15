#!/usr/bin/env python3
"""
Configuration file for the Image Caption Generator
Customize various settings here without modifying the main code.
"""

# Model Configuration
MODEL_CONFIG = {
    "model_name": "Salesforce/blip-image-captioning-base",
    "max_length": 50,
    "num_beams": 5,
    "temperature": 1.0,
    "do_sample": False
}

# Caption Generation Settings
CAPTION_CONFIG = {
    "default_tone": "Professional",  # Default tone for captions
    "max_captions_per_tone": 5,     # Number of caption variations per tone
    "include_emojis": True,         # Whether to include emojis in captions
    "caption_length_limit": 200     # Maximum length for generated captions
}

# Social Media Caption Templates
SOCIAL_CAPTION_TEMPLATES = {
    "Funny": [
        "🎯 When your {caption} game is stronger than your coffee game ☕",
        "Plot twist: This {caption} is actually a mood 😂",
        "Warning: This {caption} may cause excessive happiness ⚠️",
        "Life hack: Surround yourself with {caption} and watch the magic happen ✨",
        "Today's mood: {caption} vibes only 🎉"
    ],
    "Professional": [
        "Discovering excellence in {caption} - where quality meets innovation",
        "Elevating standards with our {caption} collection",
        "Experience the difference: {caption} redefined",
        "Setting new benchmarks in {caption} excellence",
        "Where {caption} meets sophistication and style"
    ],
    "Catchy": [
        "✨ {caption_upper} ✨ Because ordinary is so yesterday!",
        "🚀 Ready to revolutionize your {caption} experience?",
        "💫 {caption} - Because you deserve the extraordinary!",
        "🌟 Transform your world with {caption} magic!",
        "🎊 {caption} - The game-changer you've been waiting for!"
    ],
    "Romantic": [
        "💕 Love at first sight with this {caption}",
        "💖 Every {caption} tells a love story",
        "💝 Falling in love with {caption} all over again",
        "💗 {caption} - where romance meets reality",
        "💞 Sweet moments with {caption}"
    ],
    "Casual": [
        "Hey there! 👋 Check out this {caption}",
        "Just hanging out with some {caption} vibes 😊",
        "Living my best life with {caption} ✨",
        "Can't stop, won't stop with this {caption} 🚀",
        "Good vibes only with {caption} 🌟"
    ]
}

# Product-Focused Caption Templates
PRODUCT_CAPTION_TEMPLATES = [
    "Introducing {product}: {caption}",
    "{product} - Where {caption} comes to life",
    "Get ready for {product} - {caption} reimagined",
    "Say hello to {product} - {caption} perfected",
    "{product}: Because {caption} matters"
]

# Event-Focused Caption Templates
EVENT_CAPTION_TEMPLATES = [
    "Join us at {event} - {caption} awaits!",
    "{event}: Where {caption} dreams become reality",
    "Don't miss {event} - {caption} celebration!",
    "{event} - Experience {caption} like never before",
    "Mark your calendar: {event} - {caption} extravaganza!"
]

# UI Configuration
UI_CONFIG = {
    "page_title": "🖼️ Image Caption Generator",
    "page_icon": "🖼️",
    "layout": "wide",
    "sidebar_title": "📝 Additional Context",
    "main_title": "Generate intelligent captions for your images and create engaging social media content!"
}

# File Processing Configuration
FILE_CONFIG = {
    "supported_formats": ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff'],
    "max_file_size_mb": 10,  # Maximum file size in MB
    "image_resize_limit": 1024,  # Maximum dimension for processing
    "batch_size": 10  # Number of images to process in batch mode
}

# Logging Configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "file_logging": False,
    "log_file": "caption_generator.log"
}

# Performance Configuration
PERFORMANCE_CONFIG = {
    "enable_caching": True,
    "cache_ttl": 3600,  # Cache time-to-live in seconds
    "max_workers": 4,   # Maximum number of worker threads for batch processing
    "memory_limit_gb": 4  # Memory limit for processing in GB
}

# Export Configuration
EXPORT_CONFIG = {
    "default_format": "txt",  # Default export format
    "supported_formats": ["txt", "json", "csv"],
    "include_metadata": True,  # Include metadata in exports
    "auto_save": False  # Auto-save generated captions
}

# Custom Caption Styles (add your own here)
CUSTOM_CAPTION_STYLES = {
    "Poetic": [
        "Like whispers in the wind, {caption} speaks to the soul",
        "In the garden of life, {caption} blooms eternal",
        "Through time's gentle passage, {caption} remains",
        "As stars guide the night, {caption} lights our way",
        "In nature's grand symphony, {caption} plays its part"
    ],
    "Tech": [
        "🚀 Innovation meets {caption} - the future is now",
        "💻 Powered by {caption} - technology redefined",
        "🔬 Breaking boundaries with {caption}",
        "⚡ {caption} - where science meets creativity",
        "🌐 Connecting worlds through {caption}"
    ]
}

# Brand Voice Configuration
BRAND_VOICE_CONFIG = {
    "formal": {
        "tone": "Professional",
        "language_style": "formal",
        "emoji_usage": "minimal"
    },
    "casual": {
        "tone": "Casual",
        "language_style": "informal",
        "emoji_usage": "moderate"
    },
    "playful": {
        "tone": "Funny",
        "language_style": "casual",
        "emoji_usage": "heavy"
    },
    "luxury": {
        "tone": "Professional",
        "language_style": "sophisticated",
        "emoji_usage": "none"
    }
}

# Language Support (for future expansion)
LANGUAGE_CONFIG = {
    "default_language": "en",
    "supported_languages": ["en"],
    "translation_enabled": False,
    "auto_detect_language": False
}

# API Configuration (for future expansion)
API_CONFIG = {
    "enable_api": False,
    "rate_limit": 100,  # requests per hour
    "api_key_required": False,
    "endpoint": "/api/v1/caption"
}

# Customization Functions
def get_caption_templates(tone=None):
    """Get caption templates for a specific tone or all tones"""
    if tone and tone in SOCIAL_CAPTION_TEMPLATES:
        return SOCIAL_CAPTION_TEMPLATES[tone]
    return SOCIAL_CAPTION_TEMPLATES

def add_custom_style(name, templates):
    """Add a custom caption style"""
    if isinstance(templates, list) and len(templates) > 0:
        SOCIAL_CAPTION_TEMPLATES[name] = templates
        return True
    return False

def get_brand_voice_config(voice_name):
    """Get configuration for a specific brand voice"""
    return BRAND_VOICE_CONFIG.get(voice_name, BRAND_VOICE_CONFIG["casual"])

def update_model_config(**kwargs):
    """Update model configuration"""
    MODEL_CONFIG.update(kwargs)

def update_caption_config(**kwargs):
    """Update caption configuration"""
    CAPTION_CONFIG.update(kwargs)
