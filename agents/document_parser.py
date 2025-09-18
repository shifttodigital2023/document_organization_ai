"""
Document Parser Agent - Expert in reading and interpreting various document types
"""
from crewai import Agent
from tools.document_tools import DocumentExtractorTool, DirectoryScanner


class DocumentParserAgent:
    def __init__(self):
        self.document_extractor = DocumentExtractorTool()
        self.directory_scanner = DirectoryScanner()
        
    def create_agent(self) -> Agent:
        """Create the document parser agent"""
        return Agent(
            role="Document Parser Agent",
            goal="To convert each document into a plain text format and identify key information for further processing",
            backstory="""I am a meticulous librarian 👩‍🏫 with the ability to read and understand 
            documents in any format—PDFs, Word documents, text files—and prepare them for analysis. 
            My expertise lies in extracting clean, readable text from various document formats while 
            preserving the essential information and structure.""",
            tools=[self.document_extractor, self.directory_scanner],
            verbose=True,
            allow_delegation=False,
            max_iter=3
        )
    
    def scan_directory(self, directory_path: str) -> list:
        """Scan directory for supported documents"""
        return self.directory_scanner._run(directory_path)
    
    def extract_text(self, file_path: str) -> str:
        """Extract text from a document"""
        return self.document_extractor._run(file_path)
