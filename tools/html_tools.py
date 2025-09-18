"""
HTML generation tools for creating the interactive document browser
Updated for modern CrewAI API
"""
import json
import logging
from typing import List, Dict, Type
from pathlib import Path
from pydantic import BaseModel, Field

from crewai.tools import BaseTool

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HTMLGeneratorInput(BaseModel):
    documents_metadata: List[Dict] = Field(..., description="List of document metadata dictionaries")
    output_path: str = Field(..., description="Path where to save the HTML file")


class HTMLGeneratorTool(BaseTool):
    name: str = "HTML Generator"
    description: str = "Generate an interactive HTML file for browsing document metadata"
    args_schema: Type[BaseModel] = HTMLGeneratorInput
    
    def _run(self, documents_metadata: List[Dict], output_path: str) -> str:
        """
        Generate an interactive HTML file
        
        Args:
            documents_metadata: List of document metadata dictionaries
            output_path: Path where to save the HTML file
            
        Returns:
            Status message
        """
        try:
            # Generate the HTML content
            html_content = self._generate_html(documents_metadata)
            
            # Write to file
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            logger.info(f"Generated HTML file: {output_path}")
            return f"Successfully generated HTML file: {output_path}"
            
        except Exception as e:
            error_msg = f"Error generating HTML: {str(e)}"
            logger.error(error_msg)
            return error_msg
    
    def _generate_html(self, documents_metadata: List[Dict]) -> str:
        """
        Generate the complete HTML content
        """
        # Extract all unique tags for filter buttons
        all_tags = set()
        for doc in documents_metadata:
            if 'tags' in doc and isinstance(doc['tags'], list):
                all_tags.update(doc['tags'])
        
        sorted_tags = sorted(all_tags)
        
        # Convert metadata to JSON for JavaScript
        documents_json = json.dumps(documents_metadata, indent=2)
        
        html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document Browser</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem 0;
            text-align: center;
            margin-bottom: 2rem;
            border-radius: 10px;
        }}
        
        h1 {{
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
        }}
        
        .subtitle {{
            font-size: 1.1rem;
            opacity: 0.9;
        }}
        
        .controls {{
            background: white;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 2rem;
        }}
        
        .search-box {{
            width: 100%;
            padding: 12px 20px;
            font-size: 1rem;
            border: 2px solid #ddd;
            border-radius: 8px;
            margin-bottom: 1rem;
            transition: border-color 0.3s;
        }}
        
        .search-box:focus {{
            outline: none;
            border-color: #667eea;
        }}
        
        .filters {{
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 1rem;
        }}
        
        .filter-btn {{
            padding: 8px 16px;
            background: #f8f9fa;
            border: 2px solid #dee2e6;
            border-radius: 20px;
            cursor: pointer;
            transition: all 0.3s;
            font-size: 0.9rem;
        }}
        
        .filter-btn:hover {{
            background: #e9ecef;
        }}
        
        .filter-btn.active {{
            background: #667eea;
            color: white;
            border-color: #667eea;
        }}
        
        .clear-filters {{
            padding: 8px 16px;
            background: #dc3545;
            color: white;
            border: none;
            border-radius: 20px;
            cursor: pointer;
            transition: background 0.3s;
        }}
        
        .clear-filters:hover {{
            background: #c82333;
        }}
        
        .stats {{
            text-align: center;
            margin-bottom: 1rem;
            color: #666;
        }}
        
        .documents {{
            display: grid;
            gap: 1.5rem;
        }}
        
        .document-card {{
            background: white;
            border-radius: 10px;
            padding: 1.5rem;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            transition: transform 0.3s, box-shadow 0.3s;
        }}
        
        .document-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 20px rgba(0,0,0,0.15);
        }}
        
        .document-title {{
            font-size: 1.2rem;
            font-weight: bold;
            color: #333;
            margin-bottom: 0.5rem;
            word-break: break-word;
        }}
        
        .document-path {{
            font-size: 0.9rem;
            color: #666;
            margin-bottom: 1rem;
        }}
        
        .document-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
            margin-bottom: 1rem;
        }}
        
        .tag {{
            background: #e3f2fd;
            color: #1565c0;
            padding: 4px 10px;
            border-radius: 15px;
            font-size: 0.8rem;
            font-weight: 500;
        }}
        
        .view-abstract-btn {{
            background: #28a745;
            color: white;
            padding: 8px 16px;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            transition: background 0.3s;
        }}
        
        .view-abstract-btn:hover {{
            background: #218838;
        }}
        
        .modal {{
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0,0,0,0.5);
        }}
        
        .modal-content {{
            background-color: white;
            margin: 3% auto;
            padding: 2rem;
            border-radius: 10px;
            width: 90%;
            max-width: 900px;
            max-height: 85vh;
            overflow-y: auto;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }}
        
        .modal-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1rem;
            padding-bottom: 1rem;
            border-bottom: 2px solid #eee;
        }}
        
        .modal-title {{
            font-size: 1.3rem;
            font-weight: bold;
            color: #333;
        }}
        
        .close {{
            font-size: 2rem;
            font-weight: bold;
            color: #aaa;
            cursor: pointer;
            line-height: 1;
        }}
        
        .close:hover {{
            color: #000;
        }}
        
        .modal-abstract {{
            line-height: 1.8;
            font-size: 1.1rem;
            color: #444;
            white-space: pre-wrap;
            word-wrap: break-word;
            max-height: calc(85vh - 200px);
            overflow-y: auto;
            padding: 1rem 0;
        }}
        
        .modal-abstract h1, .modal-abstract h2, .modal-abstract h3 {{
            margin: 1.5rem 0 1rem 0;
            color: #333;
        }}
        
        .modal-abstract p {{
            margin-bottom: 1rem;
        }}
        
        .modal-abstract ul, .modal-abstract ol {{
            margin-left: 2rem;
            margin-bottom: 1rem;
        }}
        
        .modal-abstract code {{
            background-color: #f8f9fa;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
        }}
        
        .modal-abstract pre {{
            background-color: #f8f9fa;
            padding: 1rem;
            border-radius: 6px;
            overflow-x: auto;
            margin: 1rem 0;
        }}
        
        .no-results {{
            text-align: center;
            padding: 3rem;
            color: #666;
        }}
        
        .no-results h3 {{
            margin-bottom: 1rem;
        }}
        
        @media (max-width: 768px) {{
            .container {{
                padding: 10px;
            }}
            
            h1 {{
                font-size: 2rem;
            }}
            
            .controls {{
                padding: 1rem;
            }}
            
            .modal-content {{
                width: 95%;
                max-width: none;
                margin: 5% auto;
                padding: 1.5rem;
                max-height: 90vh;
            }}
            
            .modal-abstract {{
                font-size: 1rem;
                max-height: calc(90vh - 150px);
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>📚 Document Browser</h1>
            <p class="subtitle">AI-Powered Document Organization & Search</p>
        </header>
        
        <div class="controls">
            <input type="text" id="searchInput" class="search-box" placeholder="Search documents by filename, content, or tags...">
            
            <div class="filters">
                <span style="margin-right: 10px; font-weight: bold;">Filter by tags:</span>
                {self._generate_filter_buttons(sorted_tags)}
                <button class="clear-filters" onclick="clearAllFilters()">Clear All</button>
            </div>
            
            <div class="stats">
                <span id="documentCount">{len(documents_metadata)}</span> documents found
            </div>
        </div>
        
        <div id="documentsContainer" class="documents">
            <!-- Documents will be inserted here by JavaScript -->
        </div>
        
        <div class="no-results" id="noResults" style="display: none;">
            <h3>No documents found</h3>
            <p>Try adjusting your search terms or filters</p>
        </div>
    </div>
    
    <!-- Modal for abstract display -->
    <div id="abstractModal" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h2 class="modal-title" id="modalTitle"></h2>
                <span class="close" onclick="closeModal()">&times;</span>
            </div>
            <div class="modal-abstract" id="modalAbstract"></div>
        </div>
    </div>
    
    <script>
        // Document data
        const documentsData = {documents_json};
        let filteredDocuments = [...documentsData];
        let activeFilters = new Set();
        
        // Initialize the page
        document.addEventListener('DOMContentLoaded', function() {{
            displayDocuments(filteredDocuments);
            setupEventListeners();
        }});
        
        function setupEventListeners() {{
            // Search functionality
            document.getElementById('searchInput').addEventListener('input', function() {{
                filterDocuments();
            }});
            
            // Modal close on outside click
            window.addEventListener('click', function(event) {{
                const modal = document.getElementById('abstractModal');
                if (event.target === modal) {{
                    closeModal();
                }}
            }});
        }}
        
        function displayDocuments(documents) {{
            const container = document.getElementById('documentsContainer');
            const noResults = document.getElementById('noResults');
            
            if (documents.length === 0) {{
                container.style.display = 'none';
                noResults.style.display = 'block';
            }} else {{
                container.style.display = 'grid';
                noResults.style.display = 'none';
                
                container.innerHTML = documents.map(doc => `
                    <div class="document-card">
                        <div class="document-title">${{escapeHtml(getFileName(doc.filename))}}</div>
                        <div class="document-path">${{escapeHtml(doc.filename)}}</div>
                        <div class="document-tags">
                            ${{(doc.tags || []).map(tag => `<span class="tag">${{escapeHtml(tag)}}</span>`).join('')}}
                        </div>
                        <button class="view-abstract-btn" onclick="showAbstract(event, '${{escapeHtml(doc.filename)}}', `${{escapeHtml(doc.abstract || 'No abstract available')}}`)">
                            View Abstract
                        </button>
                    </div>
                `).join('');
            }}
            
            document.getElementById('documentCount').textContent = documents.length;
        }}
        
        function filterDocuments() {{
            const searchTerm = document.getElementById('searchInput').value.toLowerCase();
            
            filteredDocuments = documentsData.filter(doc => {{
                // Check if document matches active tag filters
                if (activeFilters.size > 0) {{
                    const docTags = new Set(doc.tags || []);
                    const hasMatchingTag = [...activeFilters].some(filter => docTags.has(filter));
                    if (!hasMatchingTag) return false;
                }}
                
                // Check if document matches search term
                if (searchTerm) {{
                    const filename = (doc.filename || '').toLowerCase();
                    const abstract = (doc.abstract || '').toLowerCase();
                    const tags = (doc.tags || []).join(' ').toLowerCase();
                    
                    return filename.includes(searchTerm) || 
                           abstract.includes(searchTerm) || 
                           tags.includes(searchTerm);
                }}
                
                return true;
            }});
            
            displayDocuments(filteredDocuments);
        }}
        
        function toggleFilter(tag) {{
            const button = event.target;
            
            if (activeFilters.has(tag)) {{
                activeFilters.delete(tag);
                button.classList.remove('active');
            }} else {{
                activeFilters.add(tag);
                button.classList.add('active');
            }}
            
            filterDocuments();
        }}
        
        function clearAllFilters() {{
            activeFilters.clear();
            document.querySelectorAll('.filter-btn').forEach(btn => {{
                btn.classList.remove('active');
            }});
            document.getElementById('searchInput').value = '';
            filterDocuments();
        }}
        
        function showAbstract(event, filename, abstract) {{
            event.stopPropagation();
            document.getElementById('modalTitle').textContent = getFileName(filename);
            
            // Convert markdown-style formatting to HTML for better display
            const formattedAbstract = formatAbstract(abstract);
            document.getElementById('modalAbstract').innerHTML = formattedAbstract;
            document.getElementById('abstractModal').style.display = 'block';
            
            // Prevent body scrolling when modal is open
            document.body.style.overflow = 'hidden';
        }}
        
        function formatAbstract(text) {{
            if (!text) return 'No abstract available';
            
            // Basic markdown-like formatting
            let formatted = text
                // Convert **bold** to <strong>
                .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                // Convert *italic* to <em>
                .replace(/\*(.*?)\*/g, '<em>$1</em>')
                // Convert # headers
                .replace(/^# (.*$)/gm, '<h1>$1</h1>')
                .replace(/^## (.*$)/gm, '<h2>$1</h2>')
                .replace(/^### (.*$)/gm, '<h3>$1</h3>')
                // Convert line breaks to proper paragraphs
                .split('\\n\\n')
                .map(para => para.trim() ? `<p>${{para.replace(/\\n/g, '<br>')}}</p>` : '')
                .join('');
            
            return formatted || `<p>${{escapeHtml(text)}}</p>`;
        }}
        
        function closeModal() {{
            document.getElementById('abstractModal').style.display = 'none';
            // Restore body scrolling
            document.body.style.overflow = '';
        }}
        
        function getFileName(path) {{
            return path.split('/').pop().split('\\\\').pop();
        }}
        
        function escapeHtml(text) {{
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }}
    </script>
</body>
</html>"""
        
        return html_template.strip()
    
    def _generate_filter_buttons(self, tags: List[str]) -> str:
        """Generate HTML for filter buttons"""
        return ''.join([
            f'<button class="filter-btn" onclick="toggleFilter(\'{tag}\')">{tag}</button>'
            for tag in tags
        ])
