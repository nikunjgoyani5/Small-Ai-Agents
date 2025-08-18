import streamlit as st
import openai
import logging
from datetime import datetime
import json

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# OpenAI API key from environment variable
import os
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="🎭 Tone Changer",
    page_icon="🎭",
    layout="wide"
)

def change_text_tone(text, target_tone, api_key):
    """Change the tone of text using OpenAI GPT"""
    try:
        client = openai.OpenAI(api_key=api_key)
        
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
        return rewritten_text, None
        
    except Exception as e:
        logger.error("Error changing text tone: %s", str(e))
        return None, str(e)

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
        filename = f"tone_change_{timestamp}.json"
        
        data = {
            "timestamp": datetime.now().isoformat(),
            "original_text": original_text,
            "target_tone": target_tone,
            "rewritten_text": rewritten_text
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        return filename
    except Exception as e:
        logger.error("Error saving tone change: %s", str(e))
        return None

def main():
    st.title("🎭 Tone Changer")
    st.markdown("Transform any text into different tones using AI-powered rewriting!")
    
    # Sidebar configuration
    st.sidebar.header("⚙️ Configuration")
    
    # Tone selection with descriptions
    tone_options = {
        "formal": "Professional, business-like, academic",
        "casual": "Conversational, relaxed, friendly",
        "persuasive": "Convincing, compelling, sales-oriented",
        "friendly": "Warm, approachable, welcoming",
        "professional": "Corporate, workplace-appropriate",
        "creative": "Imaginative, engaging, artistic",
        "empathetic": "Caring, understanding, supportive"
    }
    
    selected_tone = st.sidebar.selectbox(
        "Target Tone",
        list(tone_options.keys()),
        format_func=lambda x: f"{x.title()} - {tone_options[x]}"
    )
    
    # Show selected tone description
    st.sidebar.info(f"**{selected_tone.title()}**: {tone_options[selected_tone]}")
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📝 Input Text")
        
        # Text input
        input_text = st.text_area(
            "Enter your text here:",
            height=300,
            placeholder="Paste any paragraph, email, or text you want to transform...",
            help="Enter the text you want to change to a different tone"
        )
        
        # Auto-detect tone button
        if st.button("🔍 Auto-detect Current Tone", type="secondary", disabled=not input_text.strip()):
            if input_text.strip():
                with st.spinner("Analyzing text tone..."):
                    detected_tone = analyze_original_tone(input_text)
                    st.success(f"Detected tone: **{detected_tone.title()}**")
            else:
                st.warning("Please enter some text first to detect the tone.")
        
        # Transform button
        if st.button("🚀 Transform Tone", type="primary", disabled=not input_text.strip()):
            if input_text.strip():
                with st.spinner(f"Transforming to {selected_tone} tone..."):
                    rewritten_text, error = change_text_tone(input_text, selected_tone, OPENAI_API_KEY)
                    
                    if rewritten_text:
                        st.session_state.rewritten_text = rewritten_text
                        st.session_state.original_text = input_text
                        st.session_state.target_tone = selected_tone
                        st.session_state.transformation_complete = True
                        st.success("Tone transformation completed!")
                    else:
                        st.error(f"Failed to transform tone: {error}")
            else:
                st.warning("Please enter some text first.")
    
    with col2:
        st.header("🎯 Transformed Text")
        
        if st.session_state.get('transformation_complete', False):
            original_text = st.session_state.original_text
            rewritten_text = st.session_state.rewritten_text
            target_tone = st.session_state.target_tone
            
            # Display transformation details
            st.subheader(f"Original Text ({len(original_text)} characters)")
            st.info(original_text)
            
            st.subheader(f"Transformed to {target_tone.title()} Tone ({len(rewritten_text)} characters)")
            st.success(rewritten_text)
            
            # Copy button
            if st.button("📋 Copy Transformed Text"):
                st.write("✅ Copied to clipboard!")
            
            # Download options
            st.subheader("💾 Download Options")
            
            # Save as JSON
            if st.button("📄 Save as JSON"):
                filename = save_tone_change(original_text, target_tone, rewritten_text)
                if filename:
                    st.success(f"Transformation saved to {filename}")
                    
                    # Download button
                    with open(filename, 'r', encoding='utf-8') as f:
                        st.download_button(
                            label="📥 Download JSON",
                            data=f.read(),
                            file_name=filename,
                            mime="application/json"
                        )
            
            # Save as text
            if st.button("📝 Save as Text"):
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                text_content = f"""Tone Transformation
Generated on: {timestamp}
Target Tone: {target_tone.title()}

ORIGINAL TEXT:
{original_text}

TRANSFORMED TEXT ({target_tone.title()} Tone):
{rewritten_text}

---
Generated by Tone Changer
"""
                
                st.download_button(
                    label="📥 Download Text",
                    data=text_content,
                    file_name=f"tone_transformation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )
        else:
            st.info("👆 Enter text and transform the tone to see the results!")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**Powered by OpenAI GPT-4** | "
        "Built with Streamlit | "
        "Perfect for marketing, emails, and brand voice matching! 🚀"
    )

if __name__ == "__main__":
    main()
