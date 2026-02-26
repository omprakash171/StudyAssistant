# Study Assistant

An AI-powered study assistant that leverages Google's Gemini 2.5 Flash model to help students learn and understand various topics through natural language interactions.

## Features

- 🤖 Powered by Google's Gemini 2.5 Flash AI model
- 📚 Explains complex concepts in an easy-to-understand manner
- 🔒 Secure API key management using environment variables
- ⚡ Fast and efficient responses

## Prerequisites

- Python 3.7 or higher
- Google Gemini API key ([Get one here](https://aistudio.google.com/app/apikey))

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/StudyAssistant.git
cd StudyAssistant
```

2. Create and activate a virtual environment:

**On Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Windows (Git Bash):**

```bash
python -m venv venv
source venv/Scripts/activate
```

**On macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install required dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

1. Create a `.env` file in the project root directory:

```bash
touch .env
```

2. Add your Gemini API key to the `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

**Important:** Never commit your `.env` file to version control. It's already included in `.gitignore`.

## Usage

Run the application:

```bash
python app.py
```

### Customizing Questions

To ask different questions, modify the user input in `app.py`:

```python
output = study_assistant("Your question here")
print(output.text)
```

### Example Questions

- "Explain Generative AI"
- "What is the difference between supervised and unsupervised learning?"
- "Explain Newton's laws of motion"
- "What is photosynthesis?"

## Project Structure

```
StudyAssistant/
│
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not tracked by git)
├── .gitignore         # Git ignore file
└── README.md          # Project documentation
```

## Dependencies

- `google-genai`: Google's Generative AI Python SDK
- `python-dotenv`: Load environment variables from .env file

## Future Enhancements

- [ ] Add interactive CLI interface
- [ ] Implement conversation history
- [ ] Add support for multiple AI models
- [ ] Create a web interface using Flask/FastAPI
- [ ] Add support for image-based questions
- [ ] Implement different study modes (quiz, flashcards, etc.)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Powered by [Google Gemini AI](https://deepmind.google/technologies/gemini/)
- Built with Python

## Contact

For questions or feedback, please open an issue on GitHub.

---

**Note:** Make sure to keep your API keys secure and never share them publicly.
