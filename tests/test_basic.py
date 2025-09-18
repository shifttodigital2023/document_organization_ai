"""
Basic tests for the Document Organization AI Crew
"""
import pytest
from pathlib import Path
import sys
import os

# Add the parent directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.document_parser import DocumentParserAgent
from agents.content_analyzer import ContentAnalyzerAgent
from agents.html_generator import HTMLGeneratorAgent
from tools.document_tools import DocumentExtractorTool, DirectoryScanner


class TestDocumentTools:
    """Test document processing tools"""
    
    def test_directory_scanner_init(self):
        """Test DirectoryScanner initialization"""
        scanner = DirectoryScanner()
        assert scanner.name == "Directory Scanner"
        assert "scan" in scanner.description.lower()
    
    def test_document_extractor_init(self):
        """Test DocumentExtractorTool initialization"""
        extractor = DocumentExtractorTool()
        assert extractor.name == "Document Text Extractor"
        assert "extract" in extractor.description.lower()


class TestAgents:
    """Test AI agents"""
    
    def test_document_parser_agent(self):
        """Test DocumentParserAgent initialization"""
        agent_wrapper = DocumentParserAgent()
        agent = agent_wrapper.create_agent()
        
        assert agent.role == "Document Parser Agent"
        assert "convert" in agent.goal.lower()
        assert len(agent.tools) == 2
    
    def test_content_analyzer_agent(self):
        """Test ContentAnalyzerAgent initialization"""
        agent_wrapper = ContentAnalyzerAgent()
        agent = agent_wrapper.create_agent()
        
        assert agent.role == "Content Analyzer Agent"
        assert "abstract" in agent.goal.lower()
        assert len(agent.tools) == 2
    
    def test_html_generator_agent(self):
        """Test HTMLGeneratorAgent initialization"""
        agent_wrapper = HTMLGeneratorAgent()
        agent = agent_wrapper.create_agent()
        
        assert agent.role == "HTML Generator Agent"
        assert "html" in agent.goal.lower()
        assert len(agent.tools) == 1


class TestProjectStructure:
    """Test project structure and configuration"""
    
    def test_project_files_exist(self):
        """Test that essential project files exist"""
        project_root = Path(__file__).parent.parent
        
        # Essential files
        assert (project_root / "pyproject.toml").exists()
        assert (project_root / "README.md").exists()
        assert (project_root / "main.py").exists()
        assert (project_root / ".python-version").exists()
        assert (project_root / "config.ini").exists()
        
        # Directories
        assert (project_root / "agents").is_dir()
        assert (project_root / "tools").is_dir()
        assert (project_root / "docs").is_dir()
        assert (project_root / "output").is_dir()
    
    def test_python_version_file(self):
        """Test Python version specification"""
        project_root = Path(__file__).parent.parent
        python_version_file = project_root / ".python-version"
        
        with open(python_version_file, 'r') as f:
            version = f.read().strip()
        
        # Should be a valid version format (e.g., 3.12.11)
        version_parts = version.split('.')
        assert len(version_parts) >= 2
        assert int(version_parts[0]) == 3
        assert int(version_parts[1]) >= 8  # Python 3.8+


if __name__ == "__main__":
    pytest.main([__file__])
