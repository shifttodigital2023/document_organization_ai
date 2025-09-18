# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 🚀 Development Commands

### Setup and Installation
```bash
# Complete setup with UV (recommended)
make setup

# Install dependencies only
make install

# Install development dependencies
make dev
```

### Running the Application
```bash
# Run with default settings (./docs → ./output, llama2 model)
make run
# OR
uv run python main.py

# Run with custom model
python main.py --model llama3

# Run with custom directories
python main.py --docs /path/to/documents --output /path/to/output

# Use experimental CrewAI framework
python main.py --use-crew
```

### Testing and Quality
```bash
# Run integration test
make test

# Code formatting and linting
make format    # Black + isort formatting
make lint      # Flake8 linting
make check     # All quality checks including mypy

# Run pytest tests (if available)
uv run pytest
```

### Maintenance
```bash
# Clean generated files
make clean

# Update dependencies
make update

# Check Ollama status
make ollama-check
```

## 🏗️ Architecture Overview

This is a **CrewAI-based document organization system** that processes documents using local LLM models via Ollama.

### Core Components

**Main Orchestration** (`main.py`):
- `DocumentOrganizationCrew` class orchestrates the entire process
- Supports both direct orchestration and full CrewAI framework modes
- Includes comprehensive health checks and error handling

**Three-Agent Architecture** (`agents/`):
1. **DocumentParserAgent** - Scans directories and extracts text from PDF, DOCX, TXT, MD files
2. **ContentAnalyzerAgent** - Uses Ollama LLM to generate abstracts and tags
3. **HTMLGeneratorAgent** - Creates interactive HTML interface with search/filtering

**Tool System** (`tools/`):
- `document_tools.py` - File extraction and directory scanning
- `ollama_tools.py` - LLM integration and health monitoring  
- `html_tools.py` - HTML generation with templates

### Key Patterns

**Error Handling**: Graceful degradation - continues processing even if individual documents fail
**Health Checks**: Validates Ollama connectivity and model availability before processing
**Dual Mode**: Can run with direct orchestration or full CrewAI framework (experimental)
**Local-First**: All processing happens locally with Ollama, no external API calls

### Configuration

**Dependencies**: Uses UV for fast dependency management (see `pyproject.toml`)
**Models**: Supports any Ollama model (llama2, llama3, mistral, etc.)
**File Support**: PDF (PyPDF2), DOCX (python-docx), TXT, MD files
**Output**: Generates `index.html` and `metadata.json` in output directory

### Prerequisites

- **Python 3.10+** (CrewAI requirement)
- **Ollama** running locally with at least one model pulled
- Documents placed in `./docs/` directory (or custom path)

### Development Notes

- Uses modern Python packaging with `pyproject.toml`
- Black/isort for code formatting (line length 88)
- MyPy type checking with relaxed settings for AI libraries
- Pytest configuration with coverage reporting
- UV lock file for reproducible builds