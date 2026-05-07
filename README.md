# CareerCompass Chatbot 🤖

A production-ready Career Advisor Chatbot powered by **Google Gemini API**, designed to provide personalized career guidance and mentorship through intelligent multi-turn conversations.

## 📋 Overview

CareerCompass is an AI-powered chatbot that leverages cutting-edge LLM technology to deliver domain-specific career advice. Whether you're exploring career paths, seeking mentorship, or looking for professional guidance, this chatbot is here to help.

## ✨ Features

- **Multi-turn Conversation Memory** - Maintains context across conversations for personalized interactions
- **Domain-Specific Career Advice** - Specialized guidance in areas like Prompt Engineering and more
- **Production-Ready Architecture** - Clean, modular, and scalable codebase
- **Interactive UI** - User-friendly Streamlit interface for seamless interaction
- **API Integration** - Powered by Google Gemini for state-of-the-art responses
- **Easy Deployment** - Simple setup and deployment process

## 🛠️ Tech Stack

- **Language:** Python
- **LLM Provider:** Google Gemini API
- **Frontend Framework:** Streamlit
- **Architecture:** Modular and scalable design

## Live app - (https://career-chatbot-hzlp3ruvcb6raznhpvxmkk.streamlit.app/)

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google API Key (get it [here](https://ai.google.dev/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/PavanKumarAadelli/Career-chatbot.git
   cd Career-chatbot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - **Mac/Linux:**
     ```bash
     source venv/bin/activate
     ```
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   Create a `.env` file in the project root:
   ```env
   GOOGLE_API_KEY="your_google_api_key_here"
   ```

6. **Run the application**
   ```bash
   streamlit run src/app.py
   ```

   The chatbot will be available at `http://localhost:8501`

## 📁 Project Structure

```
Career-chatbot/
├── src/
│   ├── app.py                 # Main Streamlit application
│   ├── config.py              # Configuration settings
│   └── chatbot.py             # Core chatbot logic
├── requirements.txt           # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
└── .gitignore                 # Git ignore rules
```

## 💡 Usage

1. Start the application using the command above
2. Enter your query or career-related question in the chat interface
3. The chatbot will provide personalized advice based on your input
4. Continue the conversation - the chatbot remembers previous interactions
5. Get guidance on career paths, skills, certifications, and more

### Example Queries

- "What skills should I develop for Prompt Engineering?"
- "How can I transition into AI/ML careers?"
- "What certifications are most valuable in tech?"
- "How do I prepare for technical interviews?"

## 🔧 Configuration

You can customize the chatbot behavior by modifying `src/config.py`:

- Adjust LLM parameters (temperature, max tokens)
- Change conversation memory size
- Modify system prompts for different domains
- Configure UI themes and styling

## 📦 Dependencies

Core dependencies include:
- `streamlit` - Web UI framework
- `google-generativeai` - Google Gemini API client
- `python-dotenv` - Environment variable management
- Additional dependencies listed in `requirements.txt`

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details (if applicable).

## 🐛 Troubleshooting

### API Key Issues
- Ensure your `.env` file is in the project root
- Verify your Google API key is valid and has necessary permissions
- Check that the key is correctly formatted in `.env`

### Installation Issues
- Make sure Python 3.8+ is installed
- Try upgrading pip: `pip install --upgrade pip`
- Delete `venv` folder and recreate if issues persist

### Streamlit Port Issues
- If port 8501 is busy, run: `streamlit run src/app.py --server.port 8502`

## 📞 Support

For issues, questions, or suggestions, please:
- Open an [Issue](https://github.com/PavanKumarAadelli/Career-chatbot/issues)
- Check existing documentation
- Review the project's GitHub Discussions

## 🚧 Roadmap

- [ ] Multi-language support
- [ ] Integration with job boards
- [ ] Resume analysis feature
- [ ] Skill assessment tool
- [ ] Career path recommendations
- [ ] Analytics dashboard

## 👤 Author

**Pavan Kumar Aadelli**

- GitHub: [@PavanKumarAadelli](https://github.com/PavanKumarAadelli)
- LinkedIn: [https://www.linkedin.com/in/pavan-kumar-aadelli-1998043a0/]

## ⭐ Show Your Support

If this project helped you, please consider giving it a star on GitHub!

---

**Last Updated:** April 2026
