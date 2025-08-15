import streamlit as st
import openai
import logging
import requests
import io
from PIL import Image
import base64
from datetime import datetime
import os

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Hardcoded OpenAI API key
OPENAI_API_KEY = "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"

# Page configuration
st.set_page_config(
    page_title="🎨 Simple Idea-to-Image Generator",
    page_icon="🎨",
    layout="wide"
)

def generate_image_with_dalle(prompt, size="1024x1024", quality="standard", style="vivid"):
    """Generate image using OpenAI DALL-E 3"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size=size,
            quality=quality,
            style=style,
            n=1
        )
        
        image_url = response.data[0].url
        logger.info("Successfully generated image with DALL-E 3 for prompt: %s", prompt[:50])
        return image_url, None
        
    except Exception as e:
        logger.error("Error generating image with DALL-E 3: %s", str(e))
        return None, str(e)

def enhance_prompt_with_ai(description, style_preference, api_key):
    """Use AI to enhance the user's description for better image generation"""
    try:
        client = openai.OpenAI(api_key=api_key)
        
        system_prompt = f"""You are an expert image prompt engineer. Enhance the user's description to create a detailed, vivid prompt that will generate amazing images.

Style Preference: {style_preference}

Your task:
1. Expand the description with vivid details
2. Add artistic and visual elements
3. Include lighting, composition, and mood details
4. Make it specific enough for AI image generation
5. Keep it under 1000 characters (DALL-E limit)

Return ONLY the enhanced prompt, nothing else."""

        user_prompt = f"Enhance this description: {description}"

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=200
        )
        
        enhanced_prompt = response.choices[0].message.content.strip()
        logger.info("Successfully enhanced prompt for: %s", description[:50])
        return enhanced_prompt, None
        
    except Exception as e:
        logger.error("Error enhancing prompt: %s", str(e))
        return None, str(e)

def download_image_from_url(image_url, filename):
    """Download image from URL and return as bytes"""
    try:
        response = requests.get(image_url)
        response.raise_for_status()
        return response.content
    except Exception as e:
        logger.error("Error downloading image: %s", str(e))
        return None

def save_image_locally(image_bytes, filename):
    """Save image bytes to local file"""
    try:
        with open(filename, 'wb') as f:
            f.write(image_bytes)
        return True
    except Exception as e:
        logger.error("Error saving image locally: %s", str(e))
        return False

def main():
    st.title("🎨 **Simple Idea-to-Image Generator**")
    st.markdown("### **Transform your ideas into stunning AI-generated images in seconds!** ✨")
    
    # Add a motivational header
    st.markdown("""
    ---
    **🚀 From Text to Visual Magic in Seconds!** 
    
    This AI tool will:
    - **🎯 Turn your ideas** into detailed image prompts
    - **🎨 Generate stunning images** using DALL-E 3
    - **💾 Download instantly** with drag-and-drop ease
    
    Let's create some visual magic! ✨
    ---
    """)
    
    # Sidebar configuration
    st.sidebar.header("⚙️ **Image Settings**")
    
    # Image size selection
    size_options = {
        "1024x1024": "Square (1024x1024) - Best for most uses",
        "1792x1024": "Landscape (1792x1024) - Perfect for backgrounds",
        "1024x1792": "Portrait (1024x1792) - Great for mobile content"
    }
    
    selected_size = st.sidebar.selectbox(
        "Image Size",
        list(size_options.keys()),
        format_func=lambda x: f"{x} - {size_options[x]}",
        help="Choose the dimensions for your generated image"
    )
    
    # Image quality selection
    quality_options = {
        "standard": "Standard - Faster generation, good quality",
        "hd": "HD - Higher quality, slower generation"
    }
    
    selected_quality = st.sidebar.selectbox(
        "Image Quality",
        list(quality_options.keys()),
        format_func=lambda x: f"{x.upper()} - {quality_options[x]}",
        help="Choose the quality level for your image"
    )
    
    # Style selection
    style_options = {
        "vivid": "Vivid - Bright, colorful, dramatic images",
        "natural": "Natural - Realistic, natural-looking images"
    }
    
    selected_style = st.sidebar.selectbox(
        "Artistic Style",
        list(style_options.keys()),
        format_func=lambda x: f"{x.title()} - {style_options[x]}",
        help="Choose the artistic style for your image"
    )
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("🎯 **Input Your Idea**")
        
        # Text description input
        description = st.text_area(
            "Describe the image you want to create:",
            height=150,
            placeholder="e.g., A futuristic city skyline at sunset with flying cars and neon lights, cyberpunk style",
            help="Be as detailed as possible for better results"
        )
        
        # Style preference input
        style_preference = st.text_input(
            "Style Preference (optional):",
            placeholder="e.g., photorealistic, cartoon, oil painting, minimalist",
            help="Add specific artistic style preferences"
        )
        
        # Generate image button
        st.markdown("---")
        st.markdown("### 🚀 **Step 1: Generate Your Image**")
        
        if st.button("🎨 **Generate Amazing Image!**", type="primary", disabled=not description.strip()):
            if description.strip():
                with st.spinner("🎨 Creating your visual masterpiece..."):
                    # First, enhance the prompt with AI
                    if style_preference.strip():
                        enhanced_prompt, error = enhance_prompt_with_ai(description, style_preference, OPENAI_API_KEY)
                        if enhanced_prompt:
                            st.success("✨ **AI enhanced your description for better results!**")
                            st.info(f"**Enhanced prompt:** {enhanced_prompt}")
                            final_prompt = enhanced_prompt
                        else:
                            st.warning("Could not enhance prompt, using original description")
                            final_prompt = description
                    else:
                        final_prompt = description
                    
                    # Generate the image
                    image_url, error = generate_image_with_dalle(
                        final_prompt, 
                        selected_size, 
                        selected_quality, 
                        selected_style
                    )
                    
                    if image_url:
                        st.session_state.image_url = image_url
                        st.session_state.description = description
                        st.session_state.enhanced_prompt = final_prompt
                        st.session_state.image_generated = True
                        st.success("🎉 **Image generated successfully!**")
                    else:
                        st.error(f"Failed to generate image: {error}")
            else:
                st.warning("Please enter a description first.")
        
        # Display generation info
        if st.session_state.get('image_generated'):
            st.markdown("---")
            st.markdown("### 📊 **Generation Details**")
            
            col_info1, col_info2 = st.columns(2)
            with col_info1:
                st.info(f"**Size:** {selected_size}")
                st.info(f"**Quality:** {selected_quality.upper()}")
            with col_info2:
                st.info(f"**Style:** {selected_style.title()}")
                st.info(f"**Model:** DALL-E 3")
    
    with col2:
        st.header("🎨 **Your Generated Image**")
        
        # Display generated image
        if st.session_state.get('image_generated'):
            st.markdown("---")
            st.markdown("### ✨ **Your AI-Generated Masterpiece**")
            
            # Display the image
            image_url = st.session_state.image_url
            st.image(image_url, caption="AI-Generated Image", use_container_width=True)
            
            # Download options
            st.markdown("---")
            st.markdown("### 💾 **Download Your Image**")
            
            # Create success message
            st.success("🎉 **Congratulations!** Your image is ready for download!")
            st.info("💡 **Pro Tip**: Right-click the image above to save it directly, or use the download buttons below")
            
            # Download buttons
            col_dl1, col_dl2 = st.columns(2)
            
            with col_dl1:
                # Download as PNG
                if st.button("📥 **Download as PNG**", type="primary"):
                    try:
                        image_bytes = download_image_from_url(image_url, "generated_image.png")
                        if image_bytes:
                            st.download_button(
                                label="💾 **Save PNG File**",
                                data=image_bytes,
                                file_name=f"ai_generated_image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
                                mime="image/png"
                            )
                        else:
                            st.error("Failed to download image")
                    except Exception as e:
                        st.error(f"Download error: {str(e)}")
            
            with col_dl2:
                # Download as JPG
                if st.button("📥 **Download as JPG**", type="primary"):
                    try:
                        image_bytes = download_image_from_url(image_url, "generated_image.jpg")
                        if image_bytes:
                            st.download_button(
                                label="💾 **Save JPG File**",
                                data=image_bytes,
                                file_name=f"ai_generated_image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg",
                                mime="image/jpeg"
                            )
                        else:
                            st.error("Failed to download image")
                    except Exception as e:
                        st.error(f"Download error: {str(e)}")
            
            # Show prompt details
            st.markdown("---")
            st.markdown("### 📝 **Prompt Details**")
            
            with st.expander("🔍 **View Generation Details**", expanded=True):
                st.markdown(f"**Original Description:** {st.session_state.description}")
                if st.session_state.get('enhanced_prompt') and st.session_state.enhanced_prompt != st.session_state.description:
                    st.markdown(f"**Enhanced Prompt:** {st.session_state.enhanced_prompt}")
                st.markdown(f"**Image Size:** {selected_size}")
                st.markdown(f"**Quality:** {selected_quality.upper()}")
                st.markdown(f"**Style:** {selected_style.title()}")
                st.markdown(f"**Generated at:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Share options
            st.markdown("---")
            st.markdown("### 🔗 **Share Your Creation**")
            
            col_share1, col_share2 = st.columns(2)
            with col_share1:
                st.info("📱 **Social Media Ready**")
                st.markdown("Your image is optimized for social media sharing!")
            
            with col_share2:
                st.info("💼 **Professional Use**")
                st.markdown("Perfect for presentations, websites, and marketing!")
        
        else:
            st.markdown("---")
            st.info("👆 **Ready to create visual magic?** Enter your idea and generate an image!")
            
            # Add some motivational content
            st.markdown("### 🚀 **What You'll Get:**")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("""
                **🎯 AI-Enhanced Prompts**
                - Smart description improvement
                - Better image results
                - Professional prompt engineering
                """)
            
            with col2:
                st.markdown("""
                **🎨 High-Quality Images**
                - DALL-E 3 powered
                - Multiple sizes available
                - HD quality options
                """)
            
            with col3:
                st.markdown("""
                **💾 Instant Downloads**
                - PNG and JPG formats
                - Drag-and-drop ready
                - Social media optimized
                """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    ### 🎉 **You're Ready to Create Visual Magic!**
    
    **🎨 Powered by OpenAI DALL-E 3** | **📝 Built with Streamlit** | **✨ Perfect for creators and designers!**
    
    ---
    **💡 Pro Tips:**
    - Be specific with your descriptions for better results
    - Try different styles and sizes for variety
    - Use the AI prompt enhancement for professional results
    - Save your favorite prompts for future use
    
    **Ready to turn ideas into images? Let's create! 🎨**
    """)

if __name__ == "__main__":
    main()
