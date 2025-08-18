# 🎭 Tone Changer

An AI-powered text tone transformation tool that can rewrite any paragraph in different tones using OpenAI's GPT models. Perfect for marketing, emails, and brand voice matching!

## ✨ Features

- **7 Different Tones**: Formal, Casual, Persuasive, Friendly, Professional, Creative, Empathetic
- **AI-Powered Transformation**: Uses OpenAI GPT-4 for high-quality tone changes
- **Smart Tone Detection**: Automatically detects the current tone of your text
- **Content Preservation**: Maintains all key information while changing only the tone
- **Export Options**: Save transformations as JSON or text files
- **Copy to Clipboard**: Easy copying of transformed text

## 🎯 Use Cases

### **Marketing & Branding**
- Adapt marketing copy for different audiences
- Maintain brand voice consistency across platforms
- Transform sales pitches for different customer segments

### **Email Communication**
- Rewrite emails for different recipients (boss, colleague, client)
- Adjust formality levels based on context
- Create multiple versions of the same message

### **Content Creation**
- Transform blog posts for different platforms
- Adapt social media content for various audiences
- Rewrite academic text for general audiences

### **Business Communication**
- Adjust proposal language for different stakeholders
- Transform internal memos for external use
- Adapt customer service responses

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key (already embedded in code)

### Installation

1. **Navigate to the project directory**
   ```bash
   cd tone_changer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, navigate to the URL manually

## 📱 How to Use

### 1. **Enter Your Text**
- Paste any paragraph, email, or text in the left panel
- The text can be any length (recommended: 50-500 words)

### 2. **Select Target Tone**
- Choose from 7 different tones in the sidebar:
  - **Formal**: Professional, business-like, academic
  - **Casual**: Conversational, relaxed, friendly
  - **Persuasive**: Convincing, compelling, sales-oriented
  - **Friendly**: Warm, approachable, welcoming
  - **Professional**: Corporate, workplace-appropriate
  - **Creative**: Imaginative, engaging, artistic
  - **Empathetic**: Caring, understanding, supportive

### 3. **Transform the Tone**
- Click "🚀 Transform Tone" to generate the new version
- The AI will rewrite your text while preserving all key information

### 4. **Review & Export**
- Compare original and transformed text side by side
- Copy transformed text to clipboard
- Download as JSON or text file

## 🎨 Tone Examples

### **Original Text (Casual)**
> "Hey! Just wanted to check in and see how the project is going. We're really excited about the direction you're taking with this one."

### **Transformed to Formal**
> "I am writing to inquire about the current status of the project. We are highly enthusiastic about the strategic direction you have established."

### **Transformed to Persuasive**
> "We need to discuss the project's current status immediately. The innovative direction you're pursuing represents a game-changing opportunity that demands our full attention and support."

## 🛠️ Technical Details

### **AI Model**
- **Capability**: Advanced text understanding and rewriting
- **Quality**: Professional-grade tone transformation

### **Tone-Specific Prompts**
Each tone has carefully crafted prompts that ensure:
- Consistent tone application
- Content preservation
- Appropriate language selection
- Professional results

### **Content Preservation Rules**
1. Maintain exact same meaning
2. Preserve all key facts and information
3. Keep similar length (within 20%)
4. Preserve names, numbers, and technical terms
5. Only change tone/style, not content

## 📊 Supported Text Types

- **Business Documents**: Reports, proposals, memos
- **Marketing Content**: Ads, social media posts, brochures
- **Email Communication**: Professional, personal, marketing
- **Academic Writing**: Papers, articles, presentations
- **Creative Content**: Blog posts, stories, descriptions
- **Technical Writing**: Manuals, guides, documentation

## 🔧 Customization

### **Adding New Tones**
You can easily add new tones by modifying the `tone_prompts` dictionary in `app.py`:

```python
tone_prompts = {
    "your_new_tone": "Description of how this tone should sound...",
    # ... existing tones
}
```

### **Adjusting AI Parameters**
Modify the OpenAI API call parameters in the `change_text_tone` function:
- `temperature`: Controls creativity (0.0 = focused, 1.0 = creative)
- `max_tokens`: Maximum length of generated text
- `model`: Choose different GPT models

## 📁 Project Structure

```
tone_changer/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This documentation
```

## 🚨 Troubleshooting

### **Common Issues**

1. **"Failed to transform tone"**
   - Check your internet connection
   - Verify OpenAI API key is valid
   - Try shorter text input

2. **Slow response times**
   - OpenAI API can take 5-15 seconds
   - Longer text requires more processing time
   - Consider breaking very long text into smaller chunks

3. **Unexpected results**
   - Ensure text is clear and well-structured
   - Try different tone options
   - Check that the original text makes sense

### **Performance Tips**
- Keep input text under 500 words for best results
- Use clear, well-structured sentences
- Avoid highly technical jargon for casual tones
- Test with simple text first

## 🔮 Future Enhancements

### **Planned Features**
- **Batch Processing**: Transform multiple texts at once
- **Tone Comparison**: Side-by-side comparison of multiple tones
- **Custom Tone Creation**: Define your own tone characteristics
- **Language Support**: Multiple language support
- **Tone History**: Save and reuse previous transformations

### **Integration Possibilities**
- **API Endpoint**: REST API for programmatic access
- **Browser Extension**: Transform text on any website
- **Mobile App**: iOS/Android applications
- **Desktop App**: Native desktop application

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs and issues
- Suggest new features
- Submit pull requests
- Improve documentation
- Add new tone options

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Review error messages in the application
3. Ensure all dependencies are properly installed
4. Check your internet connection

## 🎉 Getting Started

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Run the app**: `streamlit run app.py`
3. **Enter some text**: Test with a simple paragraph
4. **Choose a tone**: Select from the 7 available options
5. **Transform**: See AI-powered tone transformation in action
6. **Export**: Save your transformations for future use

---

**Transform your text with AI-powered tone changing! 🚀**
