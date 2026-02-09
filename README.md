# Career-OS: AI Resume Assistant

An intelligent resume and cover letter generation system that automatically tailors your documents to specific job descriptions using AI agents.

## Features

- **Resume Analysis**: Compares your resume against job descriptions to identify gaps
- **Content Optimization**: Rewrites resume content to include relevant keywords and action verbs
- **LaTeX Generation**: Creates professional resume and cover letter templates in LaTeX format
- **PDF Compilation**: Compiles LaTeX files directly to PDF for easy download
- **Multi-Agent Architecture**: Uses specialized AI agents for different tasks

## Project Structure

```
Trial And Error/
├── main.py                 # Streamlit UI application
├── .env                    # API configuration (Git ignored)
├── requirements.txt        # Python dependencies
├── latex_ops.py           # LaTeX compilation utilities
├── src/
│   ├── agents.py          # AI agent definitions
│   ├── graph.py           # LangGraph workflow orchestration
│   ├── tasks.py           # Task prompts for agents
│   └── utils.py           # Helper functions (JSON parsing, etc.)
└── README.md              # This file
```

## Setup

### 1. Clone and Install

```bash
git clone <repository-url>
cd "Trial And Error"
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API

Create a `.env` file with your Groq API key:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get your Groq API key from: https://console.groq.com/keys

### 4. Run the Application

```bash
streamlit run main.py
```

The application will open at `http://localhost:8501`

## Usage

1. **Upload Resume**: Select your resume PDF file
2. **Enter Job Description**: Paste the target job description
3. **Analyze**: Click "Analyze and Generate" to process
4. **Download Results**: 
   - Download LaTeX source files (.tex)
   - Compile to PDF directly in the app
   - Download compiled PDFs

## How It Works

The application uses a multi-agent system:

1. **Strategist Agent**: Analyzes resume vs job description, identifies gaps and match score
2. **Architect Agent**: Reverse-engineers a LaTeX template based on the resume layout
3. **Writer Agent**: Rewrites resume content with relevant keywords
4. **Merger Agent**: Combines template and optimized content into final LaTeX
5. **Cover Letter Agent**: Generates a student-friendly cover letter in LaTeX

All agents run in parallel using LangGraph for efficient processing.

## API Configuration

The project uses Groq API with the `llama-3.3-70b-versatile` model. You can modify the model in `src/agents.py`:

```python
self.llm = ChatGroq(
    api_key=self.api_key, 
    model="llama-3.3-70b-versatile",  # Change model here
    temperature=0.1
)
```

## Requirements

- Python 3.8+
- Streamlit
- LangChain
- LangGraph
- Groq API key
- LaTeX installation (for PDF compilation)

See `requirements.txt` for full list.

## Troubleshooting

### Missing LaTeX
If PDF compilation fails, install LaTeX:
- **Windows**: Download from https://miktex.org/
- **macOS**: `brew install --cask mactex`
- **Linux**: `sudo apt-get install texlive-full`

### API Errors
- Verify your Groq API key is correct in `.env`
- Check your API quota at https://console.groq.com/
- Ensure internet connection is stable

### File Not Found
Make sure you're in the project directory when running Streamlit:
```bash
cd "Trial And Error"
streamlit run main.py
```

## Notes

- The `.env` file is Git-ignored for security
- Resume should be in PDF format
- Job descriptions can be pasted as plain text
- LaTeX templates are automatically created based on resume structure
- Generated files can be edited further in Overleaf or locally

## Contributing

To modify prompts and agent behavior, edit:
- `src/tasks.py`: Adjust task prompts
- `src/agents.py`: Modify LLM configuration
- `src/graph.py`: Change workflow logic

## License

Academic use only.

## Support

For issues or questions, check:
- Groq API documentation: https://console.groq.com/docs
- Streamlit documentation: https://docs.streamlit.io/
- LangChain documentation: https://python.langchain.com/
