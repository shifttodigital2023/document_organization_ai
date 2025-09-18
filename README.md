# 📚 Document Organization AI Crew

An autonomous AI-powered document organization system that scans directories, extracts content from various document formats, generates intelligent abstracts and tags using local LLM models, and creates a beautiful, searchable HTML interface.

## 🎯 Features

- **Multi-format Support**: Process PDF, DOCX, TXT, and MD files
- **AI-Powered Analysis**: Uses Ollama for intelligent content analysis
- **Smart Categorization**: Generates relevant tags and concise abstracts
- **Interactive UI**: Beautiful, responsive HTML interface with search and filtering
- **Local Processing**: Everything runs locally for privacy and security
- **CrewAI Framework**: Built with modern AI agent architecture

## 🛠️ Prerequisites

1. **Python 3.10+** (CrewAI requires Python 3.10+, tested with Python 3.12.11)
2. **Ollama** installed and running locally
   - Visit [ollama.ai](https://ollama.ai) for installation instructions
   - Pull a model: `ollama pull llama2` (or your preferred model)

## 🚀 Installation

1. Clone or download the project:
```bash
git clone <repository-url>
cd document_organization_ai
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Verify Ollama is running:
```bash
ollama list  # Should show your installed models
```

## 📁 Project Structure

```
document_organization_ai/
├── main.py              # Main execution script
├── requirements.txt     # Dependencies
├── agents/             # AI Agent implementations
│   ├── document_parser.py
│   ├── content_analyzer.py
│   └── html_generator.py
├── tools/              # Agent tools
│   ├── document_tools.py
│   ├── ollama_tools.py
│   └── html_tools.py
├── docs/               # Place your documents here
├── output/             # Generated HTML and metadata
└── README.md
```

## 🏃‍♂️ Usage

### Basic Usage

1. Place your documents in the `docs/` directory
2. Run the script:
```bash
python main.py
```

### Advanced Usage

```bash
# Specify custom directories and model
python main.py --docs /path/to/documents --output /path/to/output --model llama3

# Use full CrewAI framework (experimental)
python main.py --use-crew

# Get help
python main.py --help
```

### Command Line Options

- `--docs`: Directory containing documents to process (default: `./docs`)
- `--output`: Output directory for generated files (default: `./output`)
- `--model`: Ollama model to use (default: `llama2`)
- `--use-crew`: Use full CrewAI framework instead of direct orchestration

## 📄 Supported File Formats

- **PDF** (.pdf) - Extracts text from all pages
- **Word Documents** (.docx) - Extracts text from paragraphs
- **Text Files** (.txt) - Direct text reading
- **Markdown** (.md) - Direct text reading with markup

## 🧠 AI Agents

### 1. Document Parser Agent 👩‍🏫
- **Role**: Expert librarian for document reading
- **Responsibility**: Scans directories and extracts text from various formats
- **Tools**: Directory scanner, text extractor

### 2. Content Analyzer Agent 🧠  
- **Role**: Information analyst and summarization expert
- **Responsibility**: Generates abstracts and tags using Ollama
- **Tools**: Ollama integration, health checker

### 3. HTML Generator Agent 💻
- **Role**: Web development master
- **Responsibility**: Creates interactive HTML interface
- **Tools**: HTML template engine, JavaScript generator

## 🌐 Generated HTML Interface

The system creates a beautiful, responsive web interface with:

- **Search Bar**: Full-text search across filenames, abstracts, and tags
- **Tag Filters**: Click to filter documents by specific tags  
- **Document Cards**: Clean display of each document with metadata
- **Modal Abstracts**: Click to view full abstracts in overlay
- **Responsive Design**: Works on desktop and mobile devices
- **Real-time Filtering**: Instant updates as you type or filter

## 🔧 Configuration

### Ollama Models

You can use different models by specifying the `--model` parameter:
- `llama2` (default)
- `llama3`
- `mistral`
- `codellama`
- Any other Ollama-compatible model

### Document Processing

The system automatically:
- Handles encoding issues gracefully
- Truncates very long documents for analysis
- Generates fallback metadata if AI analysis fails
- Provides detailed logging for troubleshooting

## 🐛 Troubleshooting

### Common Issues

1. **Ollama not found**
   ```
   Error: Cannot connect to Ollama
   ```
   **Solution**: Ensure Ollama is installed and running (`ollama serve`)

2. **Model not available**
   ```
   Model 'llama2' is not available
   ```
   **Solution**: Pull the model (`ollama pull llama2`)

3. **No documents found**
   ```
   No documents found in directory
   ```
   **Solution**: Check that documents are in the correct directory and are supported formats

4. **Permission errors**
   **Solution**: Ensure the script has read access to document directory and write access to output directory

### Logging

The system provides detailed logging. Check the console output for:
- File processing status
- Ollama health checks
- Error details and suggestions

## 📊 Output Files

The system generates:

1. **`index.html`** - Interactive document browser
2. **`metadata.json`** - Raw metadata in JSON format for backup/integration
3. **Log output** - Detailed processing information

## 🔒 Privacy & Security

- All processing happens locally
- No data sent to external services
- Documents never leave your machine
- Ollama models run locally

## 🤝 Contributing

This is a demonstration project showing CrewAI capabilities. Feel free to:
- Add support for more file formats
- Enhance the AI prompts for better analysis
- Improve the HTML interface
- Add new agent capabilities

## 📝 License

This project is licensed under the MIT License

## 🙏 Acknowledgments

- Built with [CrewAI](https://crewai.com) framework
- Uses [Ollama](https://ollama.ai) for local LLM processing
- Document processing with PyPDF2 and python-docx
