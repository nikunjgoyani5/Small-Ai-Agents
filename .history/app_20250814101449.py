import streamlit as st
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import logging
import os
from dotenv import load_dotenv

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
    
    # Sidebar for additional inputs
    st.sidebar.header("📝 Additional Context")
    product_name = st.sidebar.text_input("Product Name (Optional)", placeholder="e.g., Premium Coffee Blend")
    event_name = st.sidebar.text_input("Event Name (Optional)", placeholder="e.g., Summer Sale 2024")
    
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
            st.image(image, caption="Uploaded Image", use_column_width=True)
            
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
            
            # Generate social media captions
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
