"""
Document processing tools for extracting text from various file formats
Updated for modern CrewAI API
"""
import os
import logging
from typing import List, Type
from pathlib import Path
from pydantic import BaseModel, Field

try:
    import PyPDF2
except ImportError:
    PyPDF2 = None

try:
    from docx import Document
except ImportError:
    Document = None

from crewai.tools import BaseTool

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocumentExtractorInput(BaseModel):
    file_path: str = Field(..., description="Path to the document file to extract text from")


class DocumentExtractorTool(BaseTool):
    name: str = "Document Text Extractor"
    description: str = "Extract text content from various document formats including PDF, DOCX, and TXT files"
    args_schema: Type[BaseModel] = DocumentExtractorInput

    def _run(self, file_path: str) -> str:
        """
        Extract text from a document file
        
        Args:
            file_path: Path to the document file
            
        Returns:
            Extracted text content
        """
        try:
            file_path = Path(file_path)
            
            if not file_path.exists():
                return f"Error: File {file_path} does not exist"
            
            file_extension = file_path.suffix.lower()
            
            if file_extension == '.pdf':
                return self._extract_pdf_text(file_path)
            elif file_extension == '.docx':
                return self._extract_docx_text(file_path)
            elif file_extension in ['.txt', '.md']:
                return self._extract_text_file(file_path)
            else:
                return f"Unsupported file format: {file_extension}"
                
        except Exception as e:
            logger.error(f"Error extracting text from {file_path}: {str(e)}")
            return f"Error: {str(e)}"
    
    def _extract_pdf_text(self, file_path: Path) -> str:
        """Extract text from PDF file"""
        if PyPDF2 is None:
            return "Error: PyPDF2 not installed. Please install with: pip install PyPDF2"
        
        try:
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            return f"Error reading PDF: {str(e)}"
    
    def _extract_docx_text(self, file_path: Path) -> str:
        """Extract text from DOCX file"""
        if Document is None:
            return "Error: python-docx not installed. Please install with: pip install python-docx"
        
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            return f"Error reading DOCX: {str(e)}"
    
    def _extract_text_file(self, file_path: Path) -> str:
        """Extract text from plain text file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read().strip()
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as file:
                    return file.read().strip()
            except Exception as e:
                return f"Error reading text file: {str(e)}"
        except Exception as e:
            return f"Error reading text file: {str(e)}"


class DirectoryScannerInput(BaseModel):
    directory_path: str = Field(..., description="Path to the directory to scan for supported documents")


class DirectoryScanner(BaseTool):
    name: str = "Directory Scanner"
    description: str = "Scan a directory for supported document files"
    args_schema: Type[BaseModel] = DirectoryScannerInput
    
    def _run(self, directory_path: str) -> List[str]:
        """
        Scan directory for supported document files
        
        Args:
            directory_path: Path to the directory to scan
            
        Returns:
            List of file paths
        """
        supported_extensions = {'.pdf', '.docx', '.txt', '.md'}
        
        try:
            directory = Path(directory_path)
            if not directory.exists():
                return [f"Error: Directory {directory_path} does not exist"]
            
            files = []
            for file_path in directory.rglob("*"):
                if file_path.is_file() and file_path.suffix.lower() in supported_extensions:
                    files.append(str(file_path))
            
            logger.info(f"Found {len(files)} supported documents in {directory_path}")
            return sorted(files)
            
        except Exception as e:
            logger.error(f"Error scanning directory {directory_path}: {str(e)}")
            return [f"Error: {str(e)}"]
