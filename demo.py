#!/usr/bin/env python3
"""
Demo script for the Tone Changer
This script demonstrates how to use the core functionality without the Streamlit interface.
"""

import openai
import logging
import json
from datetime import datetime

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Hardcoded OpenAI API key
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.getenv("")

def change_text_tone(text, target_tone):
    """Change the tone of text using OpenAI GPT"""
    try:
        client = openai.OpenAI(api_key=)
        
        # Tone-specific prompts for better results
        tone_prompts = {
            "formal": "Rewrite the following text in a formal, professional tone suitable for business communication, academic writing, or official documents. Maintain the same meaning but use sophisticated language and proper grammar.",
            "casual": "Rewrite the following text in a casual, conversational tone as if you're talking to a friend. Keep it friendly and relaxed while maintaining the same meaning.",
            "persuasive": "Rewrite the following text in a persuasive, compelling tone that convinces the reader. Use strong arguments, emotional appeal, and call-to-action language while keeping the same core message.",
            "friendly": "Rewrite the following text in a warm, friendly tone that builds rapport with the reader. Make it approachable and welcoming while maintaining professionalism.",
            "professional": "Rewrite the following text in a professional, corporate tone suitable for workplace communication. Use clear, concise language that conveys competence and reliability.",
            "creative": "Rewrite the following text in a creative, imaginative tone that's engaging and memorable. Use vivid language and creative expressions while keeping the same meaning.",
            "empathetic": "Rewrite the following text in an empathetic, understanding tone that shows care and compassion. Make it supportive and considerate of the reader's feelings."
        }
        
        system_prompt = f"""You are an expert copywriter and tone specialist. Your task is to rewrite text in the specified tone while maintaining the exact same meaning and key information.

{tone_prompts.get(target_tone, tone_prompts['formal'])}

Important rules:
1. Keep the same length (within 20% of original)
2. Maintain all key facts and information
3. Only change the tone/style, not the content
4. Return ONLY the rewritten text, no explanations
5. Preserve any specific names, numbers, or technical terms"""

        user_prompt = f"Text to rewrite: {text}"

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        
        rewritten_text = response.choices[0].message.content.strip()
        logger.info("Successfully changed tone to %s", target_tone)
        return rewritten_text
        
    except Exception as e:
        logger.error("Error changing text tone: %s", str(e))
        return None

def analyze_original_tone(text):
    """Analyze the original tone of the text"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        system_prompt = """Analyze the tone of the given text and classify it into one of these categories:
- Formal: Business-like, professional, academic
- Casual: Conversational, relaxed, informal
- Persuasive: Convincing, argumentative, sales-oriented
- Friendly: Warm, approachable, welcoming
- Professional: Corporate, workplace-appropriate
- Creative: Imaginative, artistic, engaging
- Empathetic: Caring, understanding, supportive

Return only the tone category name, nothing else."""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Analyze this text: {text}"}
            ],
            temperature=0.3,
            max_tokens=50
        )
        
        detected_tone = response.choices[0].message.content.strip()
        return detected_tone
        
    except Exception as e:
        logger.error("Error analyzing tone: %s", str(e))
        return "Unknown"

def save_tone_change(original_text, target_tone, rewritten_text):
    """Save the tone change to a file"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"tone_change_{timestamp}.txt"
        
        content = f"""Tone Transformation
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Target Tone: {target_tone.title()}

ORIGINAL TEXT:
{original_text}

TRANSFORMED TEXT ({target_tone.title()} Tone):
{rewritten_text}

---
Generated by Tone Changer Demo
"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        
        logger.info("Tone change saved to %s", filename)
        return filename
    except Exception as e:
        logger.error("Error saving tone change: %s", str(e))
        return None

def main():
    """Main demo function"""
    print("🎭 Tone Changer Demo")
    print("=" * 50)
    
    # Sample texts for demonstration
    sample_texts = [
        {
            "title": "Casual Email",
            "content": "Hey! Just wanted to check in and see how the project is going. We're really excited about the direction you're taking with this one. Let me know if you need any help or have questions!",
            "suggested_tone": "formal"
        },
        {
            "title": "Business Proposal",
            "content": "We propose implementing a comprehensive solution that will increase efficiency by 25% and reduce costs by 15%. This approach has been proven effective in similar organizations.",
            "suggested_tone": "persuasive"
        },
        {
            "title": "Customer Service Response",
            "content": "Thank you for contacting us regarding your recent order. We understand your concern and are working to resolve this issue as quickly as possible.",
            "suggested_tone": "empathetic"
        }
    ]
    
    print("\n📝 Sample Texts Available:")
    for i, text_data in enumerate(sample_texts, 1):
        print(f"\n{i}. {text_data['title']}")
        print(f"   Suggested tone: {text_data['suggested_tone']}")
        print(f"   Content: {text_data['content'][:80]}...")
    
    # Get user selection
    print("\n📝 Choose a sample text (1-3) or paste your own:")
    choice = input("Choice: ").strip()
    
    if choice in ['1', '2', '3']:
        selected_text = sample_texts[int(choice) - 1]
        input_text = selected_text['content']
        suggested_tone = selected_text['suggested_tone']
        print(f"\n✅ Selected: {selected_text['title']}")
    else:
        print("\n📝 Paste your text:")
        input_text = input("Text: ").strip()
        if not input_text:
            print("❌ No text provided. Exiting.")
            return
        suggested_tone = "formal"
    
    # Analyze original tone
    print(f"\n🔍 Analyzing original text tone...")
    original_tone = analyze_original_tone(input_text)
    print(f"Detected tone: {original_tone}")
    
    # Get target tone
    print(f"\n🎯 Target tone (suggested: {suggested_tone}):")
    target_tone = input("Tone [formal/casual/persuasive/friendly/professional/creative/empathetic]: ").strip().lower()
    if not target_tone:
        target_tone = suggested_tone
    
    # Validate tone
    valid_tones = ["formal", "casual", "persuasive", "friendly", "professional", "creative", "empathetic"]
    if target_tone not in valid_tones:
        print(f"❌ Invalid tone. Using default: {suggested_tone}")
        target_tone = suggested_tone
    
    # Transform tone
    print(f"\n🚀 Transforming text to {target_tone} tone...")
    rewritten_text = change_text_tone(input_text, target_tone)
    
    if not rewritten_text:
        print("❌ Failed to transform tone.")
        return
    
    # Display results
    print("\n" + "=" * 60)
    print("🎭 TONE TRANSFORMATION RESULTS")
    print("=" * 60)
    
    print(f"\n📥 Original Text ({original_tone} tone):")
    print(f"   {input_text}")
    
    print(f"\n📤 Transformed Text ({target_tone} tone):")
    print(f"   {rewritten_text}")
    
    # Save results
    print(f"\n💾 Saving transformation...")
    filename = save_tone_change(input_text, target_tone, rewritten_text)
    
    if filename:
        print(f"✅ Transformation saved to '{filename}'")
    else:
        print("❌ Failed to save transformation")
    
    print("\n🎉 Demo completed successfully!")
    print("\n💡 Tips:")
    print("   - Use the web interface for better formatting")
    print("   - Try different tones for the same text")
    print("   - Keep text under 500 words for best results")
    print("   - Save transformations for future reference")

if __name__ == "__main__":
    main()
