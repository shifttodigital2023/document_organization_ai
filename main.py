"""
Main script for Document Organization AI Crew
"""
import os
import logging
import json
from pathlib import Path
from typing import List, Dict
from crewai import Crew, Task, Process

from agents import DocumentParserAgent, ContentAnalyzerAgent, HTMLGeneratorAgent

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class DocumentOrganizationCrew:
    """Main class to orchestrate the document organization process"""
    
    def __init__(self, 
                 docs_directory: str = "./docs", 
                 output_directory: str = "./output",
                 ollama_model: str = "llama2"):
        self.docs_directory = Path(docs_directory)
        self.output_directory = Path(output_directory)
        self.ollama_model = ollama_model
        
        # Initialize agents
        self.document_parser = DocumentParserAgent()
        self.content_analyzer = ContentAnalyzerAgent(ollama_model)
        self.html_generator = HTMLGeneratorAgent()
        
        # Create output directory if it doesn't exist
        self.output_directory.mkdir(parents=True, exist_ok=True)
        
    def run(self) -> str:
        """Run the complete document organization process"""
        logger.info("🚀 Starting Document Organization AI Crew")
        
        # Step 1: Health check
        if not self._health_check():
            return "Health check failed. Cannot proceed."
        
        # Step 2: Scan directory for documents
        logger.info(f"📁 Scanning directory: {self.docs_directory}")
        file_paths = self.document_parser.scan_directory(str(self.docs_directory))
        
        if not file_paths or file_paths[0].startswith("Error"):
            logger.error(f"No documents found or error scanning directory: {file_paths}")
            return f"No documents found or error: {file_paths}"
        
        logger.info(f"Found {len(file_paths)} documents to process")
        
        # Step 3: Process each document
        documents_metadata = []
        for i, file_path in enumerate(file_paths, 1):
            logger.info(f"📄 Processing document {i}/{len(file_paths)}: {file_path}")
            
            # Extract text
            text_content = self.document_parser.extract_text(file_path)
            
            if text_content.startswith("Error"):
                logger.warning(f"Failed to extract text from {file_path}: {text_content}")
                # Still add to metadata with error info
                documents_metadata.append({
                    "filename": file_path,
                    "abstract": f"Failed to process document: {text_content}",
                    "tags": ["error", "unprocessed"]
                })
                continue
            
            # Analyze content using Ollama
            filename = os.path.basename(file_path)
            metadata = self.content_analyzer.analyze_document(text_content, filename)
            
            # Add filename to metadata
            metadata["filename"] = file_path
            documents_metadata.append(metadata)
            
            logger.info(f"✅ Processed {filename}")
        
        # Step 4: Generate HTML file
        logger.info("🌐 Generating HTML file...")
        output_path = self.output_directory / "index.html"
        result = self.html_generator.generate_html(documents_metadata, str(output_path))
        
        # Step 5: Save metadata as JSON for backup
        metadata_path = self.output_directory / "metadata.json"
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(documents_metadata, f, indent=2, ensure_ascii=False)
        
        logger.info(f"💾 Saved metadata to: {metadata_path}")
        logger.info(f"🎉 Process completed! HTML file: {output_path}")
        
        return f"Successfully processed {len(documents_metadata)} documents. HTML file: {output_path}"
    
    def _health_check(self) -> bool:
        """Perform health checks before processing"""
        logger.info("🏥 Performing health checks...")
        
        # Check if docs directory exists
        if not self.docs_directory.exists():
            logger.error(f"Documents directory does not exist: {self.docs_directory}")
            return False
        
        # Check Ollama health
        health_status = self.content_analyzer.check_ollama_health()
        
        if health_status["status"] == "error":
            logger.error(f"Ollama health check failed: {health_status['message']}")
            if "suggestion" in health_status:
                logger.info(f"Suggestion: {health_status['suggestion']}")
            return False
        
        if health_status["status"] == "warning":
            logger.warning(f"Ollama warning: {health_status['message']}")
            if "suggestion" in health_status:
                logger.info(f"Suggestion: {health_status['suggestion']}")
            return False
        
        logger.info("✅ All health checks passed")
        return True
    
    def create_crew_tasks(self) -> List[Task]:
        """Create CrewAI tasks (alternative approach using CrewAI framework)"""
        # Task 1: Document parsing
        parse_task = Task(
            description=f"Scan the directory '{self.docs_directory}' and extract text from all supported documents (PDF, DOCX, TXT, MD).",
            agent=self.document_parser.create_agent(),
            expected_output="A list of extracted text content from all documents with their file paths."
        )
        
        # Task 2: Content analysis
        analyze_task = Task(
            description="Analyze each document's text content using Ollama to generate concise abstracts (max 150 words) and relevant tags (max 5).",
            agent=self.content_analyzer.create_agent(),
            expected_output="JSON metadata for each document containing abstract and tags.",
            context=[parse_task]
        )
        
        # Task 3: HTML generation
        html_task = Task(
            description=f"Generate an interactive HTML file at '{self.output_directory}/index.html' with search and filtering capabilities.",
            agent=self.html_generator.create_agent(),
            expected_output="A fully functional HTML file with document browser interface.",
            context=[analyze_task]
        )
        
        return [parse_task, analyze_task, html_task]
    
    def run_with_crew(self) -> str:
        """Alternative method using full CrewAI framework"""
        logger.info("🚀 Starting Document Organization using CrewAI framework")
        
        # Health check
        if not self._health_check():
            return "Health check failed. Cannot proceed."
        
        # Create tasks
        tasks = self.create_crew_tasks()
        
        # Create crew
        crew = Crew(
            agents=[
                self.document_parser.create_agent(),
                self.content_analyzer.create_agent(),
                self.html_generator.create_agent()
            ],
            tasks=tasks,
            process=Process.sequential,
            verbose=2
        )
        
        # Execute
        try:
            result = crew.kickoff()
            logger.info("🎉 CrewAI execution completed!")
            return str(result)
        except Exception as e:
            logger.error(f"CrewAI execution failed: {str(e)}")
            return f"Error: {str(e)}"


def main():
    """Main function to run the document organization process"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Document Organization AI Crew")
    parser.add_argument("--docs", default="./docs", help="Directory containing documents to process")
    parser.add_argument("--output", default="./output", help="Output directory for generated files")
    parser.add_argument("--model", default="llama2", help="Ollama model to use for analysis")
    parser.add_argument("--use-crew", action="store_true", help="Use full CrewAI framework (experimental)")
    
    args = parser.parse_args()
    
    # Create the crew
    crew = DocumentOrganizationCrew(
        docs_directory=args.docs,
        output_directory=args.output,
        ollama_model=args.model
    )
    
    # Run the process
    if args.use_crew:
        result = crew.run_with_crew()
    else:
        result = crew.run()
    
    print(f"\n{result}")


if __name__ == "__main__":
    main()
