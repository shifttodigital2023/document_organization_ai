#!/bin/bash

# Document Organization AI Crew - Installation Script
# This script sets up the project with UV package manager

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "\n${BLUE}===========================================${NC}"
    echo -e "${BLUE}📚 Document Organization AI Crew${NC}"
    echo -e "${BLUE}🚀 UV Installation Script${NC}"
    echo -e "${BLUE}===========================================${NC}\n"
}

# Check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check Python version
check_python() {
    print_status "Checking Python version..."
    
    if command_exists python3; then
        PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
        
        if [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -ge 10 ]; then
            print_success "Python $PYTHON_VERSION is supported"
            return 0
        else
            print_error "Python 3.10+ is required (CrewAI requirement). Found: $PYTHON_VERSION"
            return 1
        fi
    elif command_exists python; then
        PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
        
        if [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -ge 10 ]; then
            print_success "Python $PYTHON_VERSION is supported"
            return 0
        else
            print_error "Python 3.10+ is required (CrewAI requirement). Found: $PYTHON_VERSION"
            return 1
        fi
    else
        print_error "Python is not installed"
        return 1
    fi
}

# Install UV
install_uv() {
    print_status "Installing UV package manager..."
    
    if command_exists curl; then
        curl -LsSf https://astral.sh/uv/install.sh | sh
        
        # Source the shell configuration to make uv available
        if [ -f "$HOME/.cargo/env" ]; then
            source "$HOME/.cargo/env"
        fi
        
        export PATH="$HOME/.cargo/bin:$PATH"
        
    else
        print_error "curl is required to install UV"
        print_error "Please install curl first, then run this script again"
        return 1
    fi
}

# Check UV installation
check_uv() {
    print_status "Checking UV installation..."
    
    if command_exists uv; then
        UV_VERSION=$(uv --version 2>&1)
        print_success "UV is installed: $UV_VERSION"
        return 0
    else
        print_warning "UV is not installed"
        return 1
    fi
}

# Setup project with UV
setup_project() {
    print_status "Setting up project with UV..."
    
    # Pin Python version
    print_status "Pinning Python version to 3.12..."
    uv python pin 3.12
    
    # Create lock file
    print_status "Creating lock file..."
    uv lock
    
    # Install dependencies
    print_status "Installing dependencies..."
    uv sync
    
    print_success "Project setup completed"
}

# Check Ollama
check_ollama() {
    print_status "Checking Ollama installation..."
    
    if command_exists ollama; then
        print_success "Ollama is installed"
        
        # Check if Ollama is running
        if ollama list >/dev/null 2>&1; then
            print_success "Ollama is running"
            
            # Check for models
            MODELS=$(ollama list | tail -n +2)
            if [ -n "$MODELS" ]; then
                print_success "Ollama models found"
            else
                print_warning "No Ollama models found"
                print_status "Pulling llama2 model..."
                if ollama pull llama2; then
                    print_success "llama2 model downloaded"
                else
                    print_warning "Failed to download llama2 model"
                    print_warning "You can download it later with: ollama pull llama2"
                fi
            fi
        else
            print_warning "Ollama is installed but not running"
            print_warning "Start Ollama with: ollama serve"
        fi
    else
        print_error "Ollama is not installed"
        print_error "Please install Ollama from: https://ollama.ai"
        return 1
    fi
}

# Run test
run_test() {
    print_status "Running project test..."
    
    if uv run python main.py --help >/dev/null 2>&1; then
        print_success "Project test passed"
        return 0
    else
        print_error "Project test failed"
        return 1
    fi
}

# Print usage instructions
print_usage() {
    echo -e "\n${GREEN}🎉 Installation completed successfully!${NC}\n"
    echo -e "${BLUE}📋 Next steps:${NC}"
    echo "1. Add your documents to the 'docs' directory"
    echo "2. Run: ${YELLOW}uv run python main.py${NC}"
    echo "3. Open 'output/index.html' in your browser"
    echo ""
    echo -e "${BLUE}🔧 Useful commands:${NC}"
    echo "• ${YELLOW}make setup${NC}      - Complete setup"
    echo "• ${YELLOW}make run${NC}        - Run the application"
    echo "• ${YELLOW}make test${NC}       - Run tests"
    echo "• ${YELLOW}make clean${NC}      - Clean generated files"
    echo "• ${YELLOW}make help${NC}       - Show all available commands"
    echo ""
    echo -e "${BLUE}📖 For more information, see README.md${NC}"
}

# Main installation process
main() {
    print_header
    
    # Check Python
    if ! check_python; then
        exit 1
    fi
    
    # Check/install UV
    if ! check_uv; then
        print_status "UV not found, installing..."
        if ! install_uv; then
            exit 1
        fi
        
        # Check UV again after installation
        if ! check_uv; then
            print_error "UV installation failed"
            exit 1
        fi
    fi
    
    # Setup project
    if ! setup_project; then
        print_error "Project setup failed"
        exit 1
    fi
    
    # Check Ollama (non-critical)
    check_ollama || true
    
    # Run test
    if ! run_test; then
        print_warning "Project test failed, but installation may still work"
    fi
    
    print_usage
}

# Run main function
main "$@"
