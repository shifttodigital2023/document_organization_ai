"""
HTML Generator Agent - Master of web development and data presentation
"""
from crewai import Agent
from tools.html_tools import HTMLGeneratorTool
from typing import List, Dict


class HTMLGeneratorAgent:
    def __init__(self):
        self.html_generator = HTMLGeneratorTool()
        
    def create_agent(self) -> Agent:
        """Create the HTML generator agent"""
        return Agent(
            role="HTML Generator Agent",
            goal="To create a single, interactive HTML file that displays all document metadata with filtering capabilities",
            backstory="""I transform raw data into beautiful, functional, and user-friendly interfaces. 
            My expertise lies in HTML, CSS, and JavaScript, creating dynamic web experiences from static information. 
            I am a master 💻 of web development and data presentation, specializing in creating intuitive interfaces 
            that make complex information easily accessible and searchable.""",
            tools=[self.html_generator],
            verbose=True,
            allow_delegation=False,
            max_iter=3
        )
    
    def generate_html(self, documents_metadata: List[Dict], output_path: str) -> str:
        """Generate the interactive HTML file"""
        return self.html_generator._run(documents_metadata, output_path)
