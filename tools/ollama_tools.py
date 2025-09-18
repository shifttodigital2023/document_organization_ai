"""
Ollama integration tools for content analysis and metadata generation
Updated for modern CrewAI API
"""
import json
import logging
from typing import Dict, Type
from pydantic import BaseModel, Field

try:
    import ollama
except ImportError:
    ollama = None

from crewai.tools import BaseTool

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OllamaAnalyzerInput(BaseModel):
    document_text: str = Field(..., description="The extracted text from the document to analyze")
    filename: str = Field(default="", description="Optional filename for context")


class OllamaAnalyzerTool(BaseTool):
    name: str = "Ollama Content Analyzer"
    description: str = "Analyze document content using Ollama to generate abstracts and tags"
    args_schema: Type[BaseModel] = OllamaAnalyzerInput

    def __init__(self, model_name: str = "llama2", **kwargs):
        super().__init__(**kwargs)
        # Store model_name as a private attribute that Pydantic won't validate
        object.__setattr__(self, '_model_name', model_name)
        object.__setattr__(self, '_system_prompt', """You are a specialized AI designed to analyze document content. Your only task is to generate a JSON object containing an 'abstract' and a list of 'tags'. 

The abstract must be a single, concise paragraph of no more than 150 words that captures the main points and purpose of the document.

The tags should be a list of relevant keywords, limited to a maximum of 5, that describe the document's subject and project affiliation. If a document is part of a project, include a tag formatted as 'project-X', where X is the project name or ID. Otherwise, just use content-based tags.

The output must be a valid JSON object with exactly this structure:
{
  "abstract": "Your abstract here...",
  "tags": ["tag1", "tag2", "tag3", "tag4", "tag5"]
}

Do not include any text outside of the JSON object.""")

    def _run(self, document_text: str, filename: str = "") -> Dict:
        """
        Analyze document content and generate metadata
        
        Args:
            document_text: The extracted text from the document
            filename: Optional filename for context
            
        Returns:
            Dictionary containing abstract and tags
        """
        if ollama is None:
            return {
                "error": "Ollama not installed. Please install with: pip install ollama",
                "abstract": "",
                "tags": []
            }
        
        try:
            # Prepare the user prompt
            user_prompt = f"Analyze the following document text and provide a JSON object with an abstract and tags:\n\nFilename: {filename}\n\n{document_text}"
            
            # Truncate if text is too long (most models have context limits)
            if len(user_prompt) > 8000:
                truncated_text = document_text[:7000] + "...\n[Document truncated for analysis]"
                user_prompt = f"Analyze the following document text and provide a JSON object with an abstract and tags:\n\nFilename: {filename}\n\n{truncated_text}"
            
            # Call Ollama
            response = ollama.chat(
                model=self._model_name,
                messages=[
                    {"role": "system", "content": self._system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            
            # Extract the response content
            content = response['message']['content'].strip()
            
            # Try to parse the JSON response
            try:
                metadata = json.loads(content)
                
                # Validate the response structure
                if not isinstance(metadata, dict) or 'abstract' not in metadata or 'tags' not in metadata:
                    raise ValueError("Invalid response structure")
                
                # Ensure tags is a list and limit to 5
                if not isinstance(metadata['tags'], list):
                    metadata['tags'] = []
                metadata['tags'] = metadata['tags'][:5]
                
                # Ensure abstract is not too long
                if len(metadata['abstract']) > 200:
                    metadata['abstract'] = metadata['abstract'][:200] + "..."
                
                logger.info(f"Successfully analyzed document: {filename}")
                return metadata
                
            except json.JSONDecodeError:
                # If JSON parsing fails, try to extract content manually
                logger.warning(f"Failed to parse JSON response for {filename}. Raw response: {content[:500]}...")
                return self._extract_metadata_manually(content, filename)
                
        except Exception as e:
            logger.error(f"Error analyzing document {filename}: {str(e)}")
            return {
                "error": str(e),
                "abstract": f"Error analyzing document: {str(e)}",
                "tags": ["error", "unprocessed"]
            }
    
    def _extract_metadata_manually(self, content: str, filename: str) -> Dict:
        """
        Manually extract metadata if JSON parsing fails
        """
        try:
            # Try multiple approaches to extract JSON
            json_content = None
            
            # Approach 1: Find JSON-like content between braces
            start_idx = content.find('{')
            end_idx = content.rfind('}') + 1
            
            if start_idx != -1 and end_idx > start_idx:
                json_content = content[start_idx:end_idx]
                try:
                    metadata = json.loads(json_content)
                    if isinstance(metadata, dict) and 'abstract' in metadata and 'tags' in metadata:
                        logger.info(f"Successfully extracted JSON manually for {filename}")
                        return metadata
                except json.JSONDecodeError:
                    pass
            
            # Approach 2: Try to fix common JSON issues
            if json_content:
                # Fix common issues like trailing commas, unquoted keys, etc.
                fixed_content = json_content
                
                # Remove any text before the first {
                if '{' in fixed_content:
                    fixed_content = '{' + fixed_content.split('{', 1)[1]
                
                # Remove any text after the last }
                if '}' in fixed_content:
                    fixed_content = fixed_content.rsplit('}', 1)[0] + '}'
                
                try:
                    metadata = json.loads(fixed_content)
                    if isinstance(metadata, dict) and 'abstract' in metadata and 'tags' in metadata:
                        logger.info(f"Successfully fixed and extracted JSON for {filename}")
                        return metadata
                except json.JSONDecodeError:
                    pass
            
            # Approach 3: Try to extract abstract and tags manually using regex
            import re
            abstract_match = re.search(r'"abstract"\s*:\s*"([^"]*)"', content)
            tags_match = re.search(r'"tags"\s*:\s*\[(.*?)\]', content)
            
            if abstract_match:
                abstract = abstract_match.group(1)
                tags = ["extracted-manually"]
                
                if tags_match:
                    # Extract individual tags
                    tags_str = tags_match.group(1)
                    tags = [tag.strip().strip('"\'') for tag in tags_str.split(',') if tag.strip()]
                    if not tags:
                        tags = ["extracted-manually"]
                
                logger.info(f"Manually extracted abstract and tags for {filename}")
                return {
                    "abstract": abstract[:200] + "..." if len(abstract) > 200 else abstract,
                    "tags": tags[:5]
                }
            
            # Fallback: create basic metadata
            logger.warning(f"All extraction methods failed for {filename}. Using fallback.")
            return {
                "abstract": f"Document analysis completed for {filename}, but could not parse structured output. The AI model may need better prompting.",
                "tags": ["parsing-failed", "needs-review"]
            }
            
        except Exception as e:
            logger.error(f"Manual extraction failed for {filename}: {str(e)}")
            return {
                "abstract": f"Unable to process document {filename}. Manual review required.",
                "tags": ["error", "manual-review-needed"]
            }


class OllamaHealthCheckInput(BaseModel):
    model_name: str = Field(default="llama2", description="Name of the model to check")


class OllamaHealthCheck(BaseTool):
    name: str = "Ollama Health Check"
    description: str = "Check if Ollama is running and the specified model is available"
    args_schema: Type[BaseModel] = OllamaHealthCheckInput
    
    def _run(self, model_name: str = "llama2") -> Dict:
        """
        Check Ollama health and model availability
        
        Args:
            model_name: Name of the model to check
            
        Returns:
            Dictionary with health status information
        """
        if ollama is None:
            return {
                "status": "error",
                "message": "Ollama not installed. Please install with: pip install ollama"
            }
        
        try:
            # Try to list available models
            models_response = ollama.list()
            
            # Handle new Ollama client response structure
            if hasattr(models_response, 'models'):
                models_list = models_response.models
            elif isinstance(models_response, dict) and 'models' in models_response:
                models_list = models_response['models']
            elif isinstance(models_response, list):
                models_list = models_response
            else:
                models_list = []
            
            # Extract model names safely
            available_models = []
            for model in models_list:
                if hasattr(model, 'model'):
                    # New Ollama client response format
                    available_models.append(model.model)
                elif isinstance(model, dict):
                    # Try different possible keys for the model name
                    name = model.get('name') or model.get('model') or model.get('id')
                    if name:
                        available_models.append(name)
                elif isinstance(model, str):
                    available_models.append(model)
            
            # Check if model is available (exact match or starts with model_name)
            model_found = False
            for available_model in available_models:
                if (available_model == model_name or 
                    available_model.startswith(f"{model_name}:") or
                    available_model.endswith(f":{model_name}")):
                    model_found = True
                    break
            
            if model_found:
                return {
                    "status": "healthy",
                    "model_available": True,
                    "message": f"Ollama is running and model '{model_name}' is available",
                    "available_models": available_models
                }
            else:
                return {
                    "status": "warning",
                    "model_available": False,
                    "message": f"Ollama is running but model '{model_name}' is not available",
                    "available_models": available_models,
                    "suggestion": f"Run 'ollama pull {model_name}' to download the model"
                }
                
        except Exception as e:
            return {
                "status": "error",
                "message": f"Cannot connect to Ollama: {str(e)}",
                "suggestion": "Make sure Ollama is installed and running. Visit https://ollama.ai for installation instructions."
            }
