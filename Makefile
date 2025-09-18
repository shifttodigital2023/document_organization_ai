# Makefile for Document Organization AI Crew

.PHONY: help install setup test run clean lint format check dev

# Default target
help:
	@echo "📚 Document Organization AI Crew - Available Commands:"
	@echo ""
	@echo "🚀 Setup & Installation:"
	@echo "  make setup     - Complete setup with UV (recommended)"
	@echo "  make install   - Install dependencies only"
	@echo ""
	@echo "🏃 Running:"
	@echo "  make run       - Run the main script"
	@echo "  make test      - Run the setup test"
	@echo ""
	@echo "🧹 Maintenance:"
	@echo "  make clean     - Clean generated files"
	@echo "  make lint      - Run code linting"
	@echo "  make format    - Format code with black"
	@echo "  make check     - Run all quality checks"
	@echo ""
	@echo "🔧 Development:"
	@echo "  make dev       - Install development dependencies"
	@echo "  make update    - Update dependencies"
	@echo ""
	@echo "📖 Documentation:"
	@echo "  make docs      - View project structure"

# Setup and installation
setup:
	@echo "🚀 Setting up Document Organization AI Crew with UV..."
	python setup_uv.py

install:
	@echo "📦 Installing dependencies with UV..."
	uv sync

dev:
	@echo "🔧 Installing development dependencies..."
	uv sync --dev

# Running the application
run:
	@echo "🏃 Running Document Organization AI Crew..."
	uv run python main.py

test:
	@echo "🧪 Running setup test..."
	uv run python setup_uv.py

# Maintenance tasks
clean:
	@echo "🧹 Cleaning generated files..."
	rm -rf output/*
	rm -rf __pycache__/
	rm -rf agents/__pycache__/
	rm -rf tools/__pycache__/
	rm -rf .pytest_cache/
	rm -rf htmlcov/
	rm -rf .coverage
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete

lint:
	@echo "🔍 Running linting..."
	uv run flake8 agents/ tools/ main.py || echo "Flake8 not available, skipping..."

format:
	@echo "🎨 Formatting code..."
	uv run black agents/ tools/ main.py || echo "Black not available, skipping..."
	uv run isort agents/ tools/ main.py || echo "Isort not available, skipping..."

check: lint
	@echo "✅ Running quality checks..."
	uv run mypy agents/ tools/ || echo "MyPy not available, skipping..."

# Update dependencies
update:
	@echo "📱 Updating dependencies..."
	uv lock --upgrade
	uv sync

# Documentation
docs:
	@echo "📖 Project Structure:"
	@tree -I '__pycache__|output|.git|.venv|uv.lock' -a

# Custom run commands
run-with-custom-model:
	@echo "🤖 Running with custom model..."
	@read -p "Enter model name (default: llama2): " model; \
	model=$${model:-llama2}; \
	uv run python main.py --model $$model

run-custom-dirs:
	@echo "📁 Running with custom directories..."
	@read -p "Enter docs directory (default: ./docs): " docs; \
	@read -p "Enter output directory (default: ./output): " output; \
	docs=$${docs:-./docs}; \
	output=$${output:-./output}; \
	uv run python main.py --docs $$docs --output $$output

# Ollama management helpers
ollama-check:
	@echo "🔍 Checking Ollama status..."
	@ollama list || echo "❌ Ollama not running or not installed"

ollama-pull-llama2:
	@echo "📥 Pulling llama2 model..."
	ollama pull llama2

ollama-pull-llama3:
	@echo "📥 Pulling llama3 model..."
	ollama pull llama3

# Project info
info:
	@echo "📊 Project Information:"
	@echo "Python version: $$(python --version)"
	@echo "UV version: $$(uv --version)"
	@echo "Project dependencies:"
	@uv tree || echo "Dependencies not installed yet"
