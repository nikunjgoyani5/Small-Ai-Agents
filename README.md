# 📧 Email Reply Draft Agent

An intelligent email reply drafting system powered by **OpenAI GPT-3.5** with Flan-T5 transformer model fallback, designed to cut down repetitive writing time drastically by generating professional email replies in the same tone as incoming emails.

## ✨ Features

- **AI-Powered Email Reply Generation**: Uses OpenAI GPT-3.5 for intelligent, context-aware email replies
- **Improved Context Understanding**: Better analysis of email content and generation of relevant responses
- **Tone Analysis & Matching**: Automatically detects incoming email tone and generates replies in the same style
- **Multiple Reply Variations**: Get 3 different formatting options for each generated reply
- **Gmail API Integration**: Direct access to Gmail for reading emails and sending replies
- **Flan-T5 Fallback**: Local model available when OpenAI API is not accessible
- **Professional Templates**: Pre-built templates for different business scenarios
- **Export Options**: Save drafts as JSON or text files for future reference

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Internet connection
- OpenAI API key (recommended) - [Get one here](https://platform.openai.com/api-keys)
- Gmail account (optional, for Gmail API integration)

### Installation

1. **Clone or download the project files**
   ```bash
   cd email_reply_draft
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```


 
   ```
   

   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, navigate to the URL manually

## 📱 How to Use

### 1. **Web Interface (Recommended)**
- **Paste incoming email** in the left panel
- **Select reply tone** (professional, casual, formal, friendly, urgent)
- **Add context** (optional) for better reply generation
- **Click "Generate Reply"** to create AI-powered responses
- **Get multiple variations** with different formatting options
- **Download or save** your reply drafts

### 2. **Command Line Demo**
```bash
python demo.py
```
- Interactive command-line interface
- Sample emails for testing
- Generate replies without web interface

### 3. **Gmail Integration**
- Set up Gmail API credentials
- Read emails directly from your inbox
- Send replies automatically
- Manage email threads efficiently

## 🛠️ Technical Details

### **AI Model Information**
- **Primary**: OpenAI GPT-3.5-turbo - Best quality, context-aware replies
- **Fallback**: Flan-T5 Model - Google's instruction-tuned T5 model (local, offline)
- **Model Size**: OpenAI (API-based) vs Flan-T5 Base (~1GB)
- **First Run**: OpenAI ready immediately, Flan-T5 downloads automatically

### **Supported Reply Tones**
- **Professional**: Business-appropriate, formal language
- **Casual**: Friendly, informal communication
- **Formal**: Very formal, respectful language
- **Friendly**: Warm, approachable tone
- **Urgent**: Time-sensitive, action-oriented

### **Dependencies**
- **OpenAI**: Primary AI service for high-quality replies
- **Transformers**: Hugging Face transformers library (Flan-T5)
- **PyTorch**: Deep learning framework
- **Streamlit**: Web application framework
- **Gmail API**: Google Gmail integration
