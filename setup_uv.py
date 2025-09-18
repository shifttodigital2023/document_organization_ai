"""
Setup and test script for Document Organization AI Crew using UV package manager
"""
import os
import subprocess
import sys
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def check_python_version():
    """Check if Python version is 3.8+"""
    if sys.version_info < (3, 10):
        logger.error("Python 3.10+ is required (CrewAI requirement). Current version: {}.{}".format(
            sys.version_info.major, sys.version_info.minor))
        return False
    logger.info(f"✅ Python version {sys.version_info.major}.{sys.version_info.minor} is supported")
    return True


def check_uv_installed():
    """Check if uv is installed"""
    try:
        result = subprocess.run(['uv', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            version = result.stdout.strip()
            logger.info(f"✅ UV is installed: {version}")
            return True
        else:
            logger.error("❌ UV is not working properly")
            return False
    except FileNotFoundError:
        logger.error("❌ UV is not installed")
        logger.error("Please install UV:")
        logger.error("curl -LsSf https://astral.sh/uv/install.sh | sh")
        logger.error("Or visit: https://docs.astral.sh/uv/getting-started/installation/")
        return False


def check_ollama():
    """Check if Ollama is installed and running"""
    try:
        result = subprocess.run(['ollama', 'list'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            models = result.stdout.strip().split('\n')[1:]  # Skip header
            if models and models[0]:
                logger.info(f"✅ Ollama is running with {len(models)} model(s) available")
                return True, models
            else:
                logger.warning("⚠️ Ollama is running but no models found")
                return True, []
        else:
            logger.error("❌ Ollama is not responding properly")
            return False, []
    except subprocess.TimeoutExpired:
        logger.error("❌ Ollama command timed out - service may not be running")
        return False, []
    except FileNotFoundError:
        logger.error("❌ Ollama is not installed")
        return False, []


def setup_uv_project():
    """Initialize UV project and install dependencies"""
    logger.info("📦 Setting up UV project...")
    
    try:
        # Initialize UV project if .python-version doesn't exist
        python_version_file = Path(".python-version")
        if not python_version_file.exists():
            logger.info("Initializing UV project with Python 3.12...")
            subprocess.run(['uv', 'python', 'pin', '3.12'], check=True)
        
        # Sync dependencies
        logger.info("Installing dependencies with UV...")
        subprocess.run(['uv', 'sync'], check=True)
        
        logger.info("✅ UV project setup completed")
        return True
        
    except subprocess.CalledProcessError as e:
        logger.error(f"❌ Failed to setup UV project: {e}")
        return False


def install_dependencies():
    """Install dependencies using uv"""
    logger.info("📦 Installing dependencies with UV...")
    try:
        # Install the project in development mode
        subprocess.run(['uv', 'sync', '--dev'], check=True)
        logger.info("✅ Dependencies installed successfully with UV")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"❌ Failed to install dependencies: {e}")
        return False


def create_sample_documents():
    """Create additional sample documents for testing"""
    docs_dir = Path("docs")
    
    # Create a simple text file about project beta
    beta_content = """Project Beta - Cloud Infrastructure Migration

This document outlines our cloud migration strategy for the next fiscal year.

Objectives:
- Migrate 80% of on-premises infrastructure to cloud
- Reduce operational costs by 30%
- Improve system reliability and scalability
- Enhance disaster recovery capabilities

Timeline:
Phase 1 (Q1): Assessment and planning
Phase 2 (Q2): Pilot migration of non-critical systems  
Phase 3 (Q3): Production workload migration
Phase 4 (Q4): Optimization and monitoring

Key Challenges:
- Data security and compliance requirements
- Network latency considerations
- Staff training and change management
- Legacy system compatibility

Success Metrics:
- System uptime > 99.9%
- Cost reduction targets met
- Zero data loss during migration
- User satisfaction scores > 4.5/5

The project team consists of cloud architects, security specialists, and system administrators working closely with business stakeholders to ensure smooth transition.
"""
    
    with open(docs_dir / "project_beta_migration.txt", "w") as f:
        f.write(beta_content)
    
    # Create a research proposal
    research_content = """# Research Proposal: Quantum Computing Applications

## Abstract

This research proposal outlines a comprehensive study of quantum computing applications in cryptography and optimization problems. The study aims to explore practical implementations of quantum algorithms and their potential impact on current computing paradigms.

## Problem Statement

As quantum computing technology matures, there is a growing need to understand its practical applications and limitations. Current research gaps include:

- Limited understanding of quantum advantage in real-world scenarios
- Lack of comprehensive benchmarking frameworks
- Insufficient analysis of quantum error correction effectiveness

## Methodology

Our research will employ a mixed-methods approach:

1. **Theoretical Analysis**: Mathematical modeling of quantum algorithms
2. **Experimental Implementation**: Using quantum simulators and hardware
3. **Performance Benchmarking**: Comparing quantum vs classical approaches
4. **Case Studies**: Real-world application scenarios

## Expected Outcomes

- Comprehensive framework for evaluating quantum advantage
- Performance benchmarks for major quantum algorithms
- Guidelines for practical quantum computing implementation
- Academic publications in top-tier journals

## Timeline and Budget

- Duration: 24 months
- Total budget: $450,000
- Key milestones at 6-month intervals
- Final report and recommendations delivery

## Team Expertise

Dr. Alice Quantum (Principal Investigator): 15+ years in quantum physics
Dr. Bob Classical (Co-Investigator): Expert in classical optimization
PhD student Charlie Computing: Quantum algorithm specialist

This research will contribute significantly to the field of quantum computing and provide valuable insights for future technological developments.
"""
    
    with open(docs_dir / "quantum_research_proposal.md", "w") as f:
        f.write(research_content)
        
    logger.info("✅ Additional sample documents created")


def run_test():
    """Run a test of the document organization system using UV"""
    logger.info("🧪 Running test with UV environment...")
    try:
        # Run using uv run to ensure we're in the correct environment
        result = subprocess.run(['uv', 'run', 'python', 'main.py'], 
                              capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            logger.info("✅ Test completed successfully")
            logger.info(result.stdout)
            
            # Check if HTML file was created
            html_path = Path("output/index.html")
            if html_path.exists():
                logger.info(f"✅ HTML file generated: {html_path}")
                logger.info("🌐 Open output/index.html in your browser to view results")
                return True
            else:
                logger.error("❌ HTML file not found")
                return False
        else:
            logger.error(f"❌ Test failed with return code {result.returncode}")
            logger.error(result.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        logger.error("❌ Test timed out after 5 minutes")
        return False
    except Exception as e:
        logger.error(f"❌ Test failed: {str(e)}")
        return False


def create_uv_lock():
    """Generate uv.lock file"""
    logger.info("🔒 Generating uv.lock file...")
    try:
        subprocess.run(['uv', 'lock'], check=True)
        logger.info("✅ uv.lock file generated")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"❌ Failed to generate uv.lock: {e}")
        return False


def main():
    """Main setup and test function for UV-based project"""
    logger.info("🚀 Document Organization AI Crew - UV Setup & Test")
    logger.info("=" * 60)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Check if UV is installed
    if not check_uv_installed():
        return False
    
    # Setup UV project
    if not setup_uv_project():
        return False
    
    # Generate lock file
    if not create_uv_lock():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Check Ollama
    ollama_ok, models = check_ollama()
    if not ollama_ok:
        logger.error("Please install and start Ollama:")
        logger.error("1. Visit https://ollama.ai to download")
        logger.error("2. Install Ollama")
        logger.error("3. Run 'ollama serve' to start the service")
        logger.error("4. Run 'ollama pull llama2' to download a model")
        return False
    
    if not models:
        logger.warning("No models found. Pulling llama2...")
        try:
            subprocess.run(['ollama', 'pull', 'llama2'], check=True)
            logger.info("✅ llama2 model downloaded")
        except subprocess.CalledProcessError:
            logger.error("❌ Failed to download model. Please run 'ollama pull llama2' manually")
            return False
    
    # Create additional sample documents
    create_sample_documents()
    
    # Run test
    if run_test():
        logger.info("🎉 UV setup completed successfully!")
        logger.info("\n" + "=" * 50)
        logger.info("📋 Next steps:")
        logger.info("1. Add your own documents to the 'docs' directory")
        logger.info("2. Run 'uv run python main.py' to process them")
        logger.info("3. Open 'output/index.html' to browse results")
        logger.info("\n🔧 Available UV commands:")
        logger.info("- uv run python main.py              # Run the main script")
        logger.info("- uv run python main.py --help       # Show command options")
        logger.info("- uv add <package>                    # Add new dependency")
        logger.info("- uv sync                             # Sync dependencies")
        logger.info("- uv run pytest                      # Run tests (when available)")
        return True
    else:
        logger.error("❌ Setup test failed")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
