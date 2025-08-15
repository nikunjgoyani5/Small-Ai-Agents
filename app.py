import streamlit as st
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import logging
import os
from dotenv import load_dotenv
import json
import re
from openai import OpenAI

# OpenAI API key from environment variable for Premium tier
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Image Caption Generator",
    page_icon="🖼️",
    layout="wide"
)

@st.cache_resource
def load_blip_model():
    """Load BLIP model and processor with caching"""
    try:
        logger.info("Loading BLIP model...")
        processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
        logger.info("BLIP model loaded successfully")
        return processor, model
    except Exception as e:
        logger.error("Error loading BLIP model: %s", str(e))
        st.error(f"Error loading model: {str(e)}")
        return None, None

def generate_image_caption(image, processor, model):
    """Generate caption for uploaded image using BLIP model"""
    try:
        # Preprocess image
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

def generate_premium_social_captions(base_caption, product_name, event_name, api_key, model_name="gpt-4o-mini"):
    """Use OpenAI to create advanced social media captions with deeper context.

    Returns:
        (dict|None, str|None): tuple of (captions_dict, error_message)
    """
    try:
        if not api_key:
            return None, "OpenAI API key is required for Premium captions."

        client = OpenAI(api_key=api_key)

        system_prompt = (
            "You are an expert social media copywriter. Create engaging, on-brand captions that are concise,"
            " vivid, and tailored to the specified tones. Avoid hashtags unless context demands them."
        )

        user_prompt = f"""
Base caption: "{base_caption}"
Product name: "{product_name or 'N/A'}"
Event name: "{event_name or 'N/A'}"

Task: Create 5 variations for each of these tones: Funny, Professional, Catchy.
If a product name is provided, also include a "Product-Focused" list with 5 targeted captions.
If an event name is provided, also include an "Event-Focused" list with 5 targeted captions.

Return ONLY a valid JSON object with this exact shape (omit keys that don't apply):
{{
  "Funny": ["...", "...", "...", "...", "..."],
  "Professional": ["..."],
  "Catchy": ["..."],
  "Product-Focused": ["..."],
  "Event-Focused": ["..."]
}}
"""

        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=800
            )
        except Exception as e1:
            err_text = str(e1)
            # Fallback A: temperature unsupported → retry without temperature
            if "temperature" in err_text and "unsupported" in err_text:
                try:
                    response = client.chat.completions.create(
                        model=model_name,
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        max_tokens=800
                    )
                except Exception as e1a:
                    # If the model also requires max_completion_tokens
                    if "max_tokens" in str(e1a) and "max_completion_tokens" in str(e1a):
                        response = client.chat.completions.create(
                            model=model_name,
                            messages=[
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": user_prompt}
                            ],
                            max_completion_tokens=800
                        )
                    else:
                        raise
            # Fallback B: needs max_completion_tokens instead of max_tokens
            elif "max_tokens" in err_text and "max_completion_tokens" in err_text:
                try:
                    response = client.chat.completions.create(
                        model=model_name,
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        temperature=0.7,
                        max_completion_tokens=800
                    )
                except Exception as e2:
                    # And if temperature is unsupported, remove it
                    if "temperature" in str(e2) and "unsupported" in str(e2):
                        response = client.chat.completions.create(
                            model=model_name,
                            messages=[
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": user_prompt}
                            ],
                            max_completion_tokens=800
                        )
                    else:
                        raise
            else:
                raise

        content = response.choices[0].message.content

        # Debug logging
        logger.info("Raw AI response: %s", content[:500])
        logger.info("Response length: %d", len(content))
        
        # Check if response is empty or very short
        if not content or len(content.strip()) < 10:
            logger.error("AI returned empty or very short response")
            return None, f"AI returned empty response. Content: '{content}'"

        # Multi-stage JSON parsing with fallbacks
        raw = content.strip()
        
        # Stage 1: Try direct JSON parsing
        try:
            captions = json.loads(raw)
            logger.info("Successfully parsed JSON at Stage 1")
            return captions, None
        except Exception as e1:
            logger.info("Stage 1 failed: %s", str(e1))
            pass
        
        # Stage 2: Remove markdown code fences
        if raw.startswith("```"):
            end_idx = raw.rfind("```")
            if end_idx != -1:
                inner = raw[3:end_idx].strip()
                if inner.lower().startswith("json"):
                    inner = inner[4:].strip()
                raw = inner
                logger.info("Removed code fences, cleaned content: %s", raw[:200])
        
        # Stage 3: Try parsing cleaned content
        try:
            captions = json.loads(raw)
            logger.info("Successfully parsed JSON at Stage 3")
            return captions, None
        except Exception as e3:
            logger.info("Stage 3 failed: %s", str(e3))
            pass
        
        # Stage 4: Extract JSON object using regex
        match = re.search(r"\{[\s\S]*\}", raw)
        if match:
            try:
                cleaned = match.group(0)
                logger.info("Extracted JSON with regex: %s", cleaned[:200])
                captions = json.loads(cleaned)
                logger.info("Successfully parsed JSON at Stage 4")
                return captions, None
            except Exception as e4:
                logger.info("Stage 4 failed: %s", str(e4))
                pass
        
        # Stage 5: Last resort - try to fix common JSON issues
        try:
            # Remove any trailing commas before closing braces
            fixed = re.sub(r',(\s*[}\]])', r'\1', raw)
            logger.info("Attempted JSON fix: %s", fixed[:200])
            captions = json.loads(fixed)
            logger.info("Successfully parsed JSON at Stage 5")
            return captions, None
        except Exception as e5:
            logger.info("Stage 5 failed: %s", str(e5))
            pass
        
        # If all parsing attempts fail, return error with full response details
        logger.error("All JSON parsing stages failed. Full response: %s", content)
        preview = content[:500] + "..." if len(content) > 500 else content
        return None, f"Failed to parse AI response as JSON. Response preview: {preview}"
    except Exception as e:
        logger.error("Error generating premium captions: %s", str(e))
        return None, str(e)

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

def main():
    st.title("🖼️ Image Caption Generator")
    st.markdown("Generate intelligent captions for your images and create engaging social media content!")
    
    # Load model
    processor, model = load_blip_model()
    
    if processor is None or model is None:
        st.error("Failed to load the model. Please check your internet connection and try again.")
        return
    
    # Plan selection
    st.sidebar.header("💳 Plan")
    plan = st.sidebar.radio(
        "Choose your plan",
        ["Regular (Open-source BLIP)", "Premium (OpenAI)"]
    )

    # Sidebar for additional inputs
    st.sidebar.header("📝 Additional Context")
    product_name = st.sidebar.text_input("Product Name (Optional)", placeholder="e.g., Premium Coffee Blend")
    event_name = st.sidebar.text_input("Event Name (Optional)", placeholder="e.g., Summer Sale 2024")

    # Premium configuration
    openai_api_key = None
    openai_model = None
    if plan == "Premium (OpenAI)":
        st.sidebar.header("🤖 OpenAI Settings")
        st.sidebar.success("✅ OpenAI API key is configured in code")
        openai_api_key = OPENAI_API_KEY
        openai_model = st.sidebar.selectbox(
            "OpenAI Model",
            ["gpt-5", "gpt-4o-mini", "gpt-3.5-turbo"],
            help="Choose a model for generating advanced captions"
        )
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📤 Upload Image")
        uploaded_file = st.file_uploader(
            "Choose an image file",
            type=['png', 'jpg', 'jpeg', 'gif', 'bmp'],
            help="Upload an image to generate a caption"
        )
        
        if uploaded_file is not None:
            # Display uploaded image
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_container_width=True)
            
            # Generate caption button
            if st.button("🚀 Generate Caption", type="primary"):
                with st.spinner("Generating caption..."):
                    caption = generate_image_caption(image, processor, model)
                    
                    if caption:
                        st.success("Caption generated successfully!")
                        st.subheader("📝 Generated Caption:")
                        st.write(f"**{caption}**")
                        
                        # Store caption for social media generation
                        st.session_state.base_caption = caption
                        st.session_state.image_uploaded = True
                    else:
                        st.error("Failed to generate caption. Please try again.")
    
    with col2:
        st.header("📱 Social Media Captions")
        
        if st.session_state.get('image_uploaded', False) and st.session_state.get('base_caption'):
            base_caption = st.session_state.base_caption
            
            # Generate social media captions (Regular or Premium)
            if plan == "Premium (OpenAI)":
                with st.spinner("Generating Premium captions with OpenAI..."):
                    social_captions, err = generate_premium_social_captions(
                        base_caption,
                        product_name,
                        event_name,
                        openai_api_key,
                        openai_model or "gpt-4o-mini"
                    )
                if err:
                    st.error(f"Premium caption generation failed: {err}")
                    st.warning("Falling back to Regular (BLIP) captions...")
                    social_captions = create_social_captions(base_caption, product_name, event_name)
                if not social_captions:
                    st.error("Failed to generate Premium captions. Falling back to Regular captions...")
                    social_captions = create_social_captions(base_caption, product_name, event_name)
            else:
                social_captions = create_social_captions(base_caption, product_name, event_name)
            
            # Display captions by tone
            for tone, captions_list in social_captions.items():
                st.subheader(f"{tone} Tone")
                
                # Create tabs for each tone
                tab_names = [f"Option {i+1}" for i in range(len(captions_list))]
                tabs = st.tabs(tab_names)
                
                for i, (tab, caption) in enumerate(zip(tabs, captions_list)):
                    with tab:
                        st.write(caption)
                        # Copy button
                        if st.button(f"📋 Copy Option {i+1}", key=f"copy_{tone}_{i}"):
                            st.write("✅ Copied to clipboard!")
                            st.session_state.copied_caption = caption
            
            # Download all captions
            if st.button("💾 Download All Captions"):
                caption_text = "Generated Captions:\n\n"
                for tone, captions_list in social_captions.items():
                    caption_text += f"{tone}:\n"
                    for i, caption in enumerate(captions_list):
                        caption_text += f"{i+1}. {caption}\n"
                    caption_text += "\n"
                
                st.download_button(
                    label="📥 Download Captions",
                    data=caption_text,
                    file_name="social_media_captions.txt",
                    mime="text/plain"
                )
        else:
            st.info("👆 Upload an image and generate a caption first to see social media options!")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**Powered by BLIP Transformer Model** | "
        "Built with Streamlit | "
        "Perfect for social media content creation! 🚀"
    )

if __name__ == "__main__":
    main()
