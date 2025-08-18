#!/usr/bin/env python3
"""
Demo script for the Email Reply Draft Agent
This script demonstrates how to use the core functionality without the Streamlit interface.
"""

import torch
from transformers import T5Tokenizer, T5ForConditionalGeneration
import logging
import os
from datetime import datetime
import json
import openai

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# OpenAI API Key from environment variable
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.getenv("")

def load_flan_t5_model():
    """Load Flan-T5 model and tokenizer"""
    try:
        logger.info("Loading Flan-T5 model...")
        model_name = "google/flan-t5-base"
        
        tokenizer = T5Tokenizer.from_pretrained(model_name)
        model = T5ForConditionalGeneration.from_pretrained(model_name)
        
        logger.info("Flan-T5 model loaded successfully")
        return tokenizer, model
    except Exception as e:
        logger.error("Error loading Flan-T5 model: %s", str(e))
        return None, None

def generate_email_reply_with_openai(incoming_email, tone="professional", context=""):
    try:
        # Use API key directly from code
        api_key = OPENAI_API_KEY
        if not api_key:
            print("❌ OpenAI API key not found.")
            return None
            
        openai.api_key = api_key
        
        # Improved prompt engineering for better context-aware replies
        system_prompt = f"""You are an expert email assistant that writes professional, contextually appropriate email replies. 
Your task is to analyze the incoming email and generate a reply that:
1. Directly addresses the content and questions in the incoming email
2. Matches the tone and style of the incoming email
3. Is professional, courteous, and helpful
4. Maintains the conversation flow naturally
5. Includes appropriate greetings and closings

Current tone setting: {tone}
Additional context: {context if context else 'None provided'}"""

        user_prompt = f"""Please generate an email reply to this incoming email:

INCOMING EMAIL:
{incoming_email}

Generate a reply that:
- Directly responds to what was said in the email
- Matches the tone and style of the incoming email
- Addresses any questions or requests mentioned
- Is appropriate for the context and relationship
- Maintains professional standards while being conversational

Please provide only the reply content, starting with an appropriate greeting and ending with an appropriate closing."""

        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=400,
            temperature=0.7
        )
        
        reply = response.choices[0].message.content.strip()
        logger.info("Generated email reply with OpenAI: %s", reply[:100])
        return reply
        
    except Exception as e:
        logger.error("Error generating email reply with OpenAI: %s", str(e))
        return None

def analyze_email_tone(email_text):
    """Analyze the tone of the incoming email"""
    try:
        # Simple tone analysis based on keywords
        email_lower = email_text.lower()
        
        # Formal indicators
        formal_words = ['regards', 'sincerely', 'respectfully', 'thank you', 'appreciate', 'please']
        formal_count = sum(1 for word in formal_words if word in email_lower)
        
        # Casual indicators
        casual_words = ['hey', 'hi', 'thanks', 'cool', 'awesome', 'great']
        casual_count = sum(1 for word in casual_words if word in email_lower)
        
        # Urgent indicators
        urgent_words = ['urgent', 'asap', 'immediately', 'deadline', 'important']
        urgent_count = sum(1 for word in urgent_words if word in email_lower)
        
        # Determine tone
        if urgent_count > 0:
            return "urgent"
        elif formal_count > casual_count:
            return "formal"
        elif casual_count > formal_count:
            return "casual"
        else:
            return "neutral"
            
    except Exception as e:
        logger.error("Error analyzing email tone: %s", str(e))
        return "neutral"

def create_reply_variations(base_reply, tone):
    """Create multiple reply variations"""
    variations = []
    
    if tone == "professional":
        variations = [
            f"Dear Team,\n\n{base_reply}\n\nBest regards,\n[Your Name]",
            f"Hello,\n\n{base_reply}\n\nSincerely,\n[Your Name]",
            f"Hi there,\n\n{base_reply}\n\nKind regards,\n[Your Name]"
        ]
    elif tone == "casual":
        variations = [
            f"Hey!\n\n{base_reply}\n\nThanks!\n[Your Name]",
            f"Hi,\n\n{base_reply}\n\nBest,\n[Your Name]",
            f"Hello!\n\n{base_reply}\n\nCheers,\n[Your Name]"
        ]
    elif tone == "formal":
        variations = [
            f"Dear [Recipient Name],\n\n{base_reply}\n\nRespectfully yours,\n[Your Name]",
            f"To Whom It May Concern,\n\n{base_reply}\n\nSincerely,\n[Your Name]",
            f"Dear [Recipient Name],\n\n{base_reply}\n\nYours truly,\n[Your Name]"
        ]
    else:
        variations = [
            f"Hello,\n\n{base_reply}\n\nBest regards,\n[Your Name]",
            f"Hi there,\n\n{base_reply}\n\nThanks,\n[Your Name]",
            f"Dear [Recipient Name],\n\n{base_reply}\n\nRegards,\n[Your Name]"
        ]
    
    return variations

def save_reply_draft(reply_data, output_file="email_reply_draft.txt"):
    """Save reply draft to a text file"""
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("Email Reply Draft\n")
            f.write("=" * 40 + "\n\n")
            f.write(f"Generated on: {reply_data['timestamp']}\n")
            f.write(f"Tone: {reply_data['tone']}\n")
            f.write(f"Context: {reply_data['context']}\n\n")
            f.write("INCOMING EMAIL:\n")
            f.write("-" * 20 + "\n")
            f.write(f"{reply_data['incoming_email']}\n\n")
            f.write("GENERATED REPLY:\n")
            f.write("-" * 20 + "\n")
            f.write(f"{reply_data['generated_reply']}\n\n")
            f.write("REPLY VARIATIONS:\n")
            f.write("-" * 20 + "\n")
            for i, variation in enumerate(reply_data['variations'], 1):
                f.write(f"Variation {i}:\n{variation}\n\n")
        
        logger.info("Reply draft saved to %s", output_file)
        return True
    except Exception as e:
        logger.error("Error saving reply draft: %s", str(e))
        return False

def main():
    """Main demo function"""
    print("📧 Email Reply Draft Agent Demo")
    print("=" * 50)
    
    # Load model
    tokenizer, model = load_flan_t5_model()
    if tokenizer is None or model is None:
        print("❌ Failed to load the model. Exiting.")
        return
    
    # Sample incoming emails for demonstration
    sample_emails = [
        {
            "subject": "Meeting Request",
            "content": "Hi, I would like to schedule a meeting to discuss the project timeline. Please let me know when you're available this week. Thanks!",
            "tone": "casual"
        },
        {
            "subject": "Urgent: Project Deadline",
            "content": "Dear Team, This is an urgent matter regarding the project deadline. We need to complete the deliverables by Friday. Please confirm your availability and provide status updates immediately.",
            "tone": "urgent"
        },
        {
            "subject": "Business Proposal",
            "content": "Dear Sir/Madam, I am writing to propose a business partnership opportunity. We believe there is significant potential for collaboration between our organizations. I would appreciate the opportunity to discuss this further at your convenience.",
            "tone": "formal"
        }
    ]
    
    print("\n📧 Sample Incoming Emails:")
    for i, email_data in enumerate(sample_emails, 1):
        print(f"\n{i}. {email_data['subject']}")
        print(f"   Tone: {email_data['tone']}")
        print(f"   Content: {email_data['content'][:100]}...")
    
    # Get user selection
    print("\n📝 Choose an email to reply to (1-3) or paste your own:")
    choice = input("Choice: ").strip()
    
    if choice in ['1', '2', '3']:
        selected_email = sample_emails[int(choice) - 1]
        incoming_email = selected_email['content']
        detected_tone = selected_email['tone']
        print(f"\n✅ Selected: {selected_email['subject']}")
    else:
        print("\n📧 Paste your incoming email:")
        incoming_email = input("Email content: ").strip()
        if not incoming_email:
            print("❌ No email content provided. Exiting.")
            return
        detected_tone = analyze_email_tone(incoming_email)
        print(f"🔍 Detected tone: {detected_tone}")
    
    # Get additional context
    print("\n📝 Additional context (press Enter to skip):")
    context = input("Context: ").strip()
    
    # Get desired tone
    print(f"\n🎯 Reply tone (detected: {detected_tone}):")
    tone = input("Tone [professional/casual/formal/friendly/urgent]: ").strip().lower()
    if not tone:
        tone = detected_tone
    
    # Generate reply
    print(f"\n🚀 Generating email reply with tone: {tone}")
    reply = generate_email_reply_with_openai(incoming_email, tone, context)
    
    if not reply:
        print("❌ Failed to generate reply.")
        return
    
    print(f"✅ Generated reply: {reply}")
    
    # Generate variations
    print("\n🔄 Generating reply variations...")
    variations = create_reply_variations(reply, tone)
    
    # Display results
    print("\n" + "=" * 60)
    print("📧 EMAIL REPLY DRAFT RESULTS")
    print("=" * 60)
    
    print(f"\n📥 Incoming Email:")
    print(f"   {incoming_email}")
    
    print(f"\n📤 Generated Reply:")
    print(f"   {reply}")
    
    print(f"\n🔄 Reply Variations:")
    for i, variation in enumerate(variations, 1):
        print(f"\n   Variation {i}:")
        print(f"   {variation}")
    
    # Save to file
    print(f"\n💾 Saving reply draft...")
    reply_data = {
        "timestamp": datetime.now().isoformat(),
        "incoming_email": incoming_email,
        "generated_reply": reply,
        "tone": tone,
        "context": context,
        "variations": variations
    }
    
    if save_reply_draft(reply_data):
        print("✅ Reply draft saved to 'email_reply_draft.txt'")
    else:
        print("❌ Failed to save reply draft")
    
    print("\n🎉 Demo completed successfully!")
    print("\n💡 Tips:")
    print("   - Use the web interface for better formatting")
    print("   - Integrate with Gmail API for direct email access")
    print("   - Customize tone and context for better results")
    print("   - Save drafts for future reference")

if __name__ == "__main__":
    main()
