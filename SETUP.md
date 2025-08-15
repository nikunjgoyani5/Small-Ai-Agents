# Setup Guide for Simple Idea-to-Image Generator

## Environment Variables Setup

This project now uses environment variables instead of hardcoded API keys for better security.

### Option 1: Create a .env file (Recommended)

1. Create a file named `.env` in the project root directory
2. Add your OpenAI API key:

```bash
OPENAI_API_KEY=your_actual_openai_api_key_here
```

### Option 2: Set environment variable directly

#### Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_actual_openai_api_key_here"
```

#### Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_actual_openai_api_key_here
```

#### Linux/Mac:
```bash
export OPENAI_API_KEY="your_actual_openai_api_key_here"
```

### Get Your OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key and use it in your .env file or environment variable

### Running the Application

After setting up your API key, run the application:

```bash
streamlit run app.py
```

### Features

- Generate images from text descriptions using DALL-E 3
- AI-powered prompt enhancement
- Multiple image sizes and styles
- Download and save generated images

### Security Note

- Never commit your `.env` file to version control
- Keep your API key private and secure
- The `.env` file is already in `.gitignore` to prevent accidental commits
