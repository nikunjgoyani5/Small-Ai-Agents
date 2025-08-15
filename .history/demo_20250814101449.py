#!/usr/bin/env python3
"""
Demo script for the Image Caption Generator
This script demonstrates how to use the core functionality without the Streamlit interface.
"""

import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import logging
import os
from pathlib import Path

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def load_blip_model():
    """Load BLIP model and processor"""
    try:
        logger.info("Loading BLIP model...")
        processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
        logger.info("BLIP model loaded successfully")
        return processor, model
    except Exception as e:
        logger.error("Error loading BLIP model: %s", str(e))
        return None, None

def generate_image_caption(image_path, processor, model):
    """Generate caption for an image file"""
    try:
        # Load and preprocess image
        image = Image.open(image_path)
        inputs = processor(image, return_tensors="pt")
        
        # Generate caption
        with torch.no_grad():
            out = model.generate(**inputs, max_length=50, num_beams=5)
            caption = processor.decode(out[0], skip_special_tokens=True)
        
        logger.info("Generated caption: %s", caption)
        return caption
    except Exception as e:
        logger.error("Error generating caption: %s", str(e))
        return None

def create_social_captions(base_caption, product_name="", event_name=""):
    """Create multiple social media captions in different tones"""
    captions = {}
    
    # Funny tone
    funny_captions = [
        f"🎯 When your {base_caption.lower()} game is stronger than your coffee game ☕",
        f"Plot twist: This {base_caption.lower()} is actually a mood 😂",
        f"Warning: This {base_caption.lower()} may cause excessive happiness ⚠️",
        f"Life hack: Surround yourself with {base_caption.lower()} and watch the magic happen ✨",
        f"Today's mood: {base_caption.lower()} vibes only 🎉"
    ]
    
    # Professional tone
    professional_captions = [
        f"Discovering excellence in {base_caption.lower()} - where quality meets innovation",
        f"Elevating standards with our {base_caption.lower()} collection",
        f"Experience the difference: {base_caption.lower()} redefined",
        f"Setting new benchmarks in {base_caption.lower()} excellence",
        f"Where {base_caption.lower()} meets sophistication and style"
    ]
    
    # Catchy tone
    catchy_captions = [
        f"✨ {base_caption.upper()} ✨ Because ordinary is so yesterday!",
        f"🚀 Ready to revolutionize your {base_caption.lower()} experience?",
        f"💫 {base_caption} - Because you deserve the extraordinary!",
        f"🌟 Transform your world with {base_caption.lower()} magic!",
        f"🎊 {base_caption} - The game-changer you've been waiting for!"
    ]
    
    # Product-specific captions
    if product_name:
        product_captions = [
            f"Introducing {product_name}: {base_caption}",
            f"{product_name} - Where {base_caption.lower()} comes to life",
            f"Get ready for {product_name} - {base_caption} reimagined",
            f"Say hello to {product_name} - {base_caption.lower()} perfected",
            f"{product_name}: Because {base_caption.lower()} matters"
        ]
        captions["Product-Focused"] = product_captions
    
    # Event-specific captions
    if event_name:
        event_captions = [
            f"Join us at {event_name} - {base_caption} awaits!",
            f"{event_name}: Where {base_caption.lower()} dreams become reality",
            f"Don't miss {event_name} - {base_caption} celebration!",
            f"{event_name} - Experience {base_caption.lower()} like never before",
            f"Mark your calendar: {event_name} - {base_caption} extravaganza!"
        ]
        captions["Event-Focused"] = event_captions
    
    captions["Funny"] = funny_captions
    captions["Professional"] = professional_captions
    captions["Catchy"] = catchy_captions
    
    return captions

def save_captions_to_file(captions, output_file="generated_captions.txt"):
    """Save all generated captions to a text file"""
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("Generated Social Media Captions\n")
            f.write("=" * 40 + "\n\n")
            
            for tone, captions_list in captions.items():
                f.write(f"{tone}:\n")
                f.write("-" * len(tone) + "\n")
                for i, caption in enumerate(captions_list, 1):
                    f.write(f"{i}. {caption}\n")
                f.write("\n")
        
        logger.info("Captions saved to %s", output_file)
        return True
    except Exception as e:
        logger.error("Error saving captions: %s", str(e))
        return False

def main():
    """Main demo function"""
    print("🖼️  Image Caption Generator Demo")
    print("=" * 40)
    
    # Load model
    processor, model = load_blip_model()
    if processor is None or model is None:
        print("❌ Failed to load the model. Exiting.")
        return
    
    # Get image path from user
    print("\n📁 Enter the path to your image file:")
    image_path = input("Image path: ").strip().strip('"')
    
    # Check if file exists
    if not os.path.exists(image_path):
        print(f"❌ File not found: {image_path}")
        return
    
    # Generate caption
    print("\n🚀 Generating caption...")
    caption = generate_image_caption(image_path, processor, model)
    
    if not caption:
        print("❌ Failed to generate caption.")
        return
    
    print(f"✅ Generated caption: {caption}")
    
    # Get additional context
    print("\n📝 Additional context (press Enter to skip):")
    product_name = input("Product name: ").strip()
    event_name = input("Event name: ").strip()
    
    # Generate social media captions
    print("\n📱 Generating social media captions...")
    social_captions = create_social_captions(caption, product_name, event_name)
    
    # Display captions
    print("\n" + "=" * 50)
    print("📱 SOCIAL MEDIA CAPTIONS")
    print("=" * 50)
    
    for tone, captions_list in social_captions.items():
        print(f"\n🎯 {tone.upper()} TONE:")
        print("-" * (len(tone) + 7))
        for i, caption_text in enumerate(captions_list, 1):
            print(f"{i}. {caption_text}")
    
    # Save to file
    print(f"\n💾 Saving captions to file...")
    if save_captions_to_file(social_captions):
        print("✅ Captions saved to 'generated_captions.txt'")
    else:
        print("❌ Failed to save captions")
    
    print("\n🎉 Demo completed successfully!")

if __name__ == "__main__":
    main()
