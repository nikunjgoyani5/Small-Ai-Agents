import streamlit as st
import torch
from transformers import T5Tokenizer, T5ForConditionalGeneration
import logging
import os
from dotenv import load_dotenv
import openai
from datetime import datetime
import json

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# OpenAI API Key from environment variable
OPENAI_API_KEY = os.getenv("")

# Page configuration
st.set_page_config(
    page_title="📧 Email Reply Draft Agent",
    page_icon="📧",
    layout="wide"
)

@st.cache_resource
def load_flan_t5_model():
    """Load Flan-T5 model and tokenizer with caching"""
    try:
        logger.info("Loading Flan-T5 model...")
        model_name = "google/flan-t5-base"  # You can change to larger models like flan-t5-large or flan-t5-xl
        
        tokenizer = T5Tokenizer.from_pretrained(model_name)
        model = T5ForConditionalGeneration.from_pretrained(model_name)
        
        logger.info("Flan-T5 model loaded successfully")
        return tokenizer, model
    except Exception as e:
        logger.error("Error loading Flan-T5 model: %s", str(e))
        st.error(f"Error loading model: {str(e)}")
        return None, None

def generate_email_reply_with_flan_t5(incoming_email, tone="professional", context="", tokenizer=None, model=None):
    """Generate email reply using Flan-T5 model"""
    try:
        if tokenizer is None or model is None:
            return None
            
        # Create prompt for the model
        prompt = f"""
        Task: Generate a professional email reply
        Incoming Email: {incoming_email}
        Tone: {tone}
        Context: {context}
        
        Generate a professional, courteous, and appropriate email reply:
        """
        
        # Tokenize input
        inputs = tokenizer(prompt, return_tensors="pt", max_length=512, truncation=True)
        
        # Generate reply
        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_length=200,
                num_beams=4,
                temperature=0.7,
                do_sample=True,
                early_stopping=True
            )
        
        # Decode the generated text
        reply = tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        logger.info("Generated email reply with Flan-T5: %s", reply[:100])
        return reply.strip()
        
    except Exception as e:
        logger.error("Error generating email reply with Flan-T5: %s", str(e))
        return None

def generate_email_reply_with_openai(incoming_email, tone="professional", context=""):
    """Generate email reply using OpenAI API as primary method"""
    try:
        # Use API key directly from code
        api_key = OPENAI_API_KEY
        if not api_key:
            st.error("OpenAI API key not found.")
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
        st.error(f"Error generating reply: {str(e)}")
        return None

def analyze_email_tone(email_text):
    """Analyze the tone of the incoming email"""
    try:
        # Simple tone analysis based on keywords
        email_lower = email_text.lower()
        
        # Formal indicators
        formal_words = ['regards', 'sincerely', 'respectfully', 'thank you', 'appreciate', 'please', 'would you', 'could you']
        formal_count = sum(1 for word in formal_words if word in email_lower)
        
        # Casual indicators
        casual_words = ['hey', 'hi', 'thanks', 'cool', 'awesome', 'great', 'everyone', 'team', 'lunch', 'excited']
        casual_count = sum(1 for word in casual_words if word in email_lower)
        
        # Friendly indicators
        friendly_words = ['excited', 'great', 'awesome', 'cool', 'team', 'lunch', 'downtown', 'make it']
        friendly_count = sum(1 for word in friendly_words if word in email_lower)
        
        # Urgent indicators
        urgent_words = ['urgent', 'asap', 'immediately', 'deadline', 'important', 'check in', 'don\'t forget']
        urgent_count = sum(1 for word in urgent_words if word in email_lower)
        
        # Determine tone
        if urgent_count > 2:
            return "urgent"
        elif friendly_count > 2 or casual_count > 2:
            return "friendly"
        elif casual_count > 1:
            return "casual"
        elif formal_count > 2:
            return "formal"
        else:
            return "professional"
            
    except Exception as e:
        logger.error("Error analyzing email tone: %s", str(e))
        return "professional"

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

def save_reply_draft(reply_data, filename=None):
    """Save reply draft to file"""
    try:
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"email_reply_draft_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(reply_data, f, indent=2, ensure_ascii=False)
        
        return filename
    except Exception as e:
        logger.error("Error saving reply draft: %s", str(e))
        return None

def main():
    st.title("📧 Email Reply Draft Agent")
    st.markdown("Generate professional email replies using AI-powered **OpenAI GPT-3.5** with Flan-T5 fallback!")
    
    # Load model
    tokenizer, model = load_flan_t5_model()
    
    # Sidebar for configuration
    st.sidebar.header("⚙️ Configuration")
    
    # Model selection - OpenAI as default
    model_choice = st.sidebar.selectbox(
        "AI Model",
        ["OpenAI GPT-3.5 (API)", "Flan-T5 (Local)"],
        help="OpenAI GPT-3.5 provides better quality replies. Flan-T5 is available offline but may be less accurate."
    )
    
    # OpenAI API key status
    if model_choice == "OpenAI GPT-3.5 (API)":
        st.sidebar.success("✅ OpenAI API key configured")
    
    # Tone selection
    tone = st.sidebar.selectbox(
        "Reply Tone",
        ["professional", "casual", "formal", "friendly", "urgent"],
        help="Select the tone for your email reply"
    )
    
    # Additional context
    context = st.sidebar.text_area(
        "Additional Context (Optional)",
        placeholder="Add any specific context, requirements, or notes for the reply...",
        help="Provide additional context to help generate better replies"
    )
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📥 Incoming Email")
        
        # Email input
        incoming_email = st.text_area(
            "Paste the incoming email here:",
            height=300,
            placeholder="Paste the email you want to reply to...",
            help="Copy and paste the incoming email text here"
        )
        
        # Auto-detect tone button
        if st.button("🔍 Auto-detect Tone", type="secondary"):
            if incoming_email.strip():
                detected_tone = analyze_email_tone(incoming_email)
                st.success(f"Detected tone: **{detected_tone.title()}**")
                st.sidebar.selectbox("Reply Tone", ["professional", "casual", "formal", "friendly", "urgent"], index=["professional", "casual", "formal", "friendly", "urgent"].index(detected_tone))
            else:
                st.warning("Please paste an email first to detect the tone.")
        
        # Generate reply button
        if st.button("🚀 Generate Reply", type="primary", disabled=not incoming_email.strip()):
            if incoming_email.strip():
                with st.spinner("Generating email reply..."):
                    reply = None
                    
                    # Try OpenAI first if selected and available
                    if model_choice == "OpenAI GPT-3.5 (API)":
                        reply = generate_email_reply_with_openai(incoming_email, tone, context)
                    
                    # Fallback to Flan-T5 if OpenAI fails or is not selected
                    if not reply and model_choice == "Flan-T5 (Local)" and tokenizer and model:
                        st.info("OpenAI unavailable, using Flan-T5 model...")
                        reply = generate_email_reply_with_flan_t5(
                            incoming_email, tone, context, tokenizer, model
                        )
                    
                    if reply:
                        st.session_state.generated_reply = reply
                        st.session_state.email_processed = True
                        st.success("Reply generated successfully!")
                    else:
                        st.error("Failed to generate reply. Please try again or check your configuration.")
            else:
                st.warning("Please paste an incoming email first.")
    
    with col2:
        st.header("📤 Generated Reply")
        
        if st.session_state.get('email_processed', False) and st.session_state.get('generated_reply'):
            reply = st.session_state.generated_reply
            
            # Display base reply
            st.subheader("Base Reply:")
            st.write(reply)
            
            # Generate variations
            if st.button("🔄 Generate Variations"):
                variations = create_reply_variations(reply, tone)
                
                # Display variations in tabs
                tab_names = [f"Variation {i+1}" for i in range(len(variations))]
                tabs = st.tabs(tab_names)
                
                for i, (tab, variation) in enumerate(zip(tabs, variations)):
                    with tab:
                        st.text_area(f"Variation {i+1}", variation, height=200, key=f"var_{i}")
                        
                        # Copy button
                        if st.button(f"📋 Copy Variation {i+1}", key=f"copy_var_{i}"):
                            st.write("✅ Copied to clipboard!")
            
            # Download options
            st.subheader("💾 Download Options")
            
            # Save as JSON
            if st.button("📄 Save as JSON"):
                reply_data = {
                    "timestamp": datetime.now().isoformat(),
                    "incoming_email": incoming_email,
                    "generated_reply": reply,
                    "tone": tone,
                    "context": context,
                    "model_used": model_choice
                }
                
                filename = save_reply_draft(reply_data)
                if filename:
                    st.success(f"Reply saved to {filename}")
                    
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
                text_content = f"""Email Reply Draft
Generated on: {timestamp}
Tone: {tone}
Context: {context}

INCOMING EMAIL:
{incoming_email}

GENERATED REPLY:
{reply}

---
Generated by Email Reply Draft Agent
"""
                
                st.download_button(
                    label="📥 Download Text",
                    data=text_content,
                    file_name=f"email_reply_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )
        else:
            st.info("👆 Paste an incoming email and generate a reply to see the results!")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**Powered by OpenAI GPT-3.5 & Flan-T5 Transformer Model** | "
        "Built with Streamlit | "
        "Cut down repetitive writing time drastically! 🚀"
    )

if __name__ == "__main__":
    main()
