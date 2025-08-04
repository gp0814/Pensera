# Pensera - AI Blog Assistant ✍️

Your intelligent partner for crafting stunning, SEO-optimized blog posts with the power of AI.

## 🌟 Features

- **Smart Title Generation**: Generate 10 creative, SEO-friendly blog titles from any topic
- **Interactive Title Selection**: Click on suggested titles to automatically populate your blog form
- **Keyword Management**: Add and manage SEO keywords with an intuitive tag system
- **AI-Powered Content Creation**: Generate high-quality, original blog posts using advanced language models
- **Customizable Length**: Control blog post length from 400 to 2000 words
- **Modern UI**: Beautiful, dark-themed interface with gradient effects and smooth animations
- **Copy-Friendly**: Easy content copying for immediate use

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- A Groq API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/pensera-ai-blog-assistant.git
   cd pensera-ai-blog-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   
   Navigate to `http://localhost:8501` to start using Pensera!

## 📦 Dependencies

```
streamlit
langchain-groq
python-dotenv
```

Create a `requirements.txt` file with these dependencies:

```txt
streamlit>=1.28.0
langchain-groq>=0.1.0
python-dotenv>=1.0.0
```

## 🛠️ How to Use

### Step 1: Generate Titles
1. Enter your blog topic in the "Blog Topic" field
2. Click "Generate Titles" to get 10 AI-generated title suggestions
3. Click on any suggested title to automatically select it

### Step 2: Create Your Blog
1. Your selected title will appear in the "Blog Title" field (or enter your own)
2. Set your desired word count using the slider (400-2000 words)
3. Add relevant keywords by typing them in the keywords field and pressing Enter
4. Remove keywords by clicking the ❌ button next to each tag
5. Click "Generate Blog Post" to create your content

### Step 3: Copy and Use
1. View your generated blog post in the expandable section
2. Click "Copy to Clipboard" to copy the markdown-formatted content
3. Paste it into your preferred blog platform or editor

## 🔧 Configuration

### API Setup

1. **Get a Groq API Key**:
   - Visit [Groq Cloud](https://console.groq.com)
   - Sign up for an account
   - Generate an API key

2. **Environment Variables**:
   - Create a `.env` file in your project root
   - Add your API key: `GROQ_API_KEY=your_key_here`

### Model Configuration

The app uses the `llama3-70b-8192` model by default. You can modify this in the `load_llm()` function:

```python
model_name='llama3-70b-8192',  # Change this to use different models
temperature=0.75  # Adjust creativity (0.0 to 1.0)
```

## 🎨 Customization

### Styling
The app uses custom CSS for a modern, dark-themed interface. You can modify the styling in the `load_css()` function.

### Prompts
Customize the AI behavior by modifying the prompt templates:
- `prompt_template_for_title_suggestion`: Controls title generation
- `prompt_template_for_blog_post`: Controls blog content generation

## 📁 Project Structure

```
pensera-ai-blog-assistant/
│
├── app.py                 # Main Streamlit application
├── .env                   # Environment variables (create this)
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── .gitignore            # Git ignore file
```

## 🐛 Troubleshooting

### Common Issues

1. **API Key Error**
   - Ensure your `.env` file exists and contains the correct API key
   - Verify your Groq API key is valid and has sufficient credits

2. **Import Errors**
   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Check your Python version (3.8+ required)

3. **Streamlit Issues**
   - Try clearing the Streamlit cache: `streamlit cache clear`
   - Restart the application

### Error Messages

- **"API key missing in environment"**: Check your `.env` file
- **"Failed to load the language model"**: Verify your API key and internet connection
- **"Blog generation failed"**: Check your API key limits and try again

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/) for the web interface
- Powered by [Groq](https://groq.com/) for fast AI inference
- Uses [LangChain](https://langchain.com/) for AI model integration

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Open an issue on GitHub
3. Contact the maintainers

---

**Made with ❤️ for content creators and bloggers everywhere**
