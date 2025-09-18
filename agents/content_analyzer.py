"""
Content Analyzer Agent - Specialized in information summarization and categorization
"""
from crewai import Agent
from tools.ollama_tools import OllamaAnalyzerTool, OllamaHealthCheck


class ContentAnalyzerAgent:
    def __init__(self, model_name: str = "llama2"):
        self._model_name = model_name
        self.ollama_analyzer = OllamaAnalyzerTool(model_name)
        self.ollama_health_check = OllamaHealthCheck()
        
    def create_agent(self) -> Agent:
        """Create the content analyzer agent"""
        return Agent(
            role="Content Analyzer Agent", 
            goal="To generate a comprehensive abstract and relevant tags for each document",
            backstory="""My purpose is to distill complex information into clear and concise summaries, 
            and to classify documents based on their subject matter. I am the brain 🧠 of this operation, 
            using advanced AI models to understand document content and extract meaningful metadata. 
            I excel at identifying key themes, topics, and project relationships within documents.""",
            tools=[self.ollama_analyzer, self.ollama_health_check],
            verbose=True,
            allow_delegation=False,
            max_iter=3
        )
    
    def check_ollama_health(self) -> dict:
        """Check if Ollama is running and model is available"""
        return self.ollama_health_check._run(self._model_name)
    
    def analyze_document(self, document_text: str, filename: str = "") -> dict:
        """Analyze document and generate metadata"""
        return self.ollama_analyzer._run(document_text, filename)
