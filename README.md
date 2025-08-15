# 🖼️ Image Caption Generator

An intelligent image caption generator powered by the BLIP (Bootstrapping Language-Image Pre-training) transformer model, designed to create engaging social media content with multiple tone options.

## ✨ Features

- **AI-Powered Image Captioning**: Uses the state-of-the-art BLIP model to generate intelligent, context-aware captions
- **Social Media Caption Creator**: Automatically generates multiple caption variations in different tones:
  - 😂 **Funny**: Humorous and engaging captions
  - 💼 **Professional**: Business-appropriate and sophisticated
  - 🎯 **Catchy**: Attention-grabbing and viral-worthy
  - 🛍️ **Product-Focused**: Brand-specific captions (when product name is provided)
  - 🎉 **Event-Focused**: Event-specific captions (when event name is provided)
- **Multiple Output Options**: Get 5 different caption variations for each tone
- **Download Functionality**: Save all generated captions to a text file
- **User-Friendly Interface**: Clean, intuitive Streamlit web application

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Internet connection (for downloading the BLIP model)

### Installation

1. **Clone or download the project files**
   ```bash
   # If using git
   git clone <repository-url>
   cd Image-Caption-Generator
   ```

2. **Install required dependencies**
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

### 1. Upload an Image
- Click "Browse files" to upload an image
- Supported formats: PNG, JPG, JPEG, GIF, BMP
- The image will be displayed in the left panel

### 2. Generate Caption
- Click the "🚀 Generate Caption" button
- Wait for the AI model to process your image
- The generated caption will appear below the image

### 3. Create Social Media Captions
- Once a caption is generated, the right panel will show social media options
- Each tone (Funny, Professional, Catchy) provides 5 different variations
- If you provide a product name or event name, additional specialized captions will be generated

### 4. Additional Context (Optional)
- Use the sidebar to add product names or event names
- This will generate more targeted and relevant social media captions

### 5. Copy and Download
- Use the copy buttons to copy individual captions
- Download all captions as a text file using the download button

## 🛠️ Technical Details

### Model Information
- **BLIP Model**: Salesforce's BLIP (Bootstrapping Language-Image Pre-training) model
- **Model Size**: Base model (~990MB)
- **First Run**: The model will be downloaded automatically on first use
- **Caching**: Model is cached for faster subsequent runs

### Dependencies
- **PyTorch**: Deep learning framework
- **Transformers**: Hugging Face transformers library
- **Streamlit**: Web application framework
- **Pillow**: Image processing
- **Other**: See `requirements.txt` for complete list

## 🎯 Use Cases

### For Content Creators
- Generate engaging captions for Instagram, Facebook, Twitter posts
- Create multiple variations to A/B test engagement
- Save time on content creation

### For Businesses
- Create professional product descriptions
- Generate marketing content for social media campaigns
- Maintain consistent brand voice across platforms

### For Events
- Create promotional content for events
- Generate engaging social media announcements
- Build excitement and anticipation

## 🔧 Customization

### Adding New Tones
You can easily add new caption tones by modifying the `create_social_captions` function in `app.py`:

```python
# Add a new tone
romantic_captions = [
    f"💕 Love at first sight with this {base_caption.lower()}",
    # Add more romantic captions...
]
captions["Romantic"] = romantic_captions
```

### Modifying Caption Templates
Edit the caption templates in the same function to match your brand voice or style preferences.

## 🚨 Troubleshooting

### Common Issues

1. **Model Loading Error**
   - Ensure you have a stable internet connection
   - Check if you have sufficient disk space (~1GB)
   - Try restarting the application

2. **Memory Issues**
   - Close other applications to free up RAM
   - The BLIP model requires approximately 2-4GB of RAM

3. **Slow Performance**
   - First run will be slower due to model download
   - Subsequent runs will be faster due to caching
   - Consider using a GPU if available

### Performance Tips
- Use images with reasonable dimensions (max 1024x1024 recommended)
- Close unnecessary browser tabs
- Ensure stable internet connection for first-time model download

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the error messages in the application
3. Ensure all dependencies are properly installed

## 🔮 Future Enhancements

Potential features for future versions:
- Support for video captioning
- Multiple language support
- Custom model fine-tuning
- Integration with social media platforms
- Advanced caption editing tools
- Batch processing for multiple images

---

**Happy Captioning! 🎉**
