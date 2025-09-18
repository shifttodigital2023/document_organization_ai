#!/usr/bin/env python3
"""
Quick test script to verify the updated CrewAI integration works
"""
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

def test_tool_imports():
    """Test that all tools can be imported and instantiated"""
    print("Testing tool imports...")
    
    try:
        from tools.document_tools import DocumentExtractorTool, DirectoryScanner
        print("✅ Document tools imported successfully")
        
        # Test instantiation
        extractor = DocumentExtractorTool()
        scanner = DirectoryScanner()
        print("✅ Document tools instantiated successfully")
        
    except Exception as e:
        print(f"❌ Document tools failed: {e}")
        return False
    
    try:
        from tools.ollama_tools import OllamaAnalyzerTool, OllamaHealthCheck
        print("✅ Ollama tools imported successfully")
        
        # Test instantiation
        analyzer = OllamaAnalyzerTool()
        health = OllamaHealthCheck()
        print("✅ Ollama tools instantiated successfully")
        
    except Exception as e:
        print(f"❌ Ollama tools failed: {e}")
        return False
    
    try:
        from tools.html_tools import HTMLGeneratorTool
        print("✅ HTML tools imported successfully")
        
        # Test instantiation
        html_gen = HTMLGeneratorTool()
        print("✅ HTML tools instantiated successfully")
        
    except Exception as e:
        print(f"❌ HTML tools failed: {e}")
        return False
    
    return True

def test_agent_imports():
    """Test that all agents can be imported and instantiated"""
    print("\nTesting agent imports...")
    
    try:
        from agents import DocumentParserAgent, ContentAnalyzerAgent, HTMLGeneratorAgent
        print("✅ Agents imported successfully")
        
        # Test instantiation
        parser = DocumentParserAgent()
        analyzer = ContentAnalyzerAgent()
        html_gen = HTMLGeneratorAgent()
        print("✅ Agents instantiated successfully")
        
        # Test agent creation
        parser_agent = parser.create_agent()
        analyzer_agent = analyzer.create_agent()
        html_agent = html_gen.create_agent()
        print("✅ CrewAI agents created successfully")
        
    except Exception as e:
        print(f"❌ Agents failed: {e}")
        return False
    
    return True

def test_basic_functionality():
    """Test basic functionality"""
    print("\nTesting basic functionality...")
    
    try:
        from tools.document_tools import DirectoryScanner
        scanner = DirectoryScanner()
        
        # Test directory scanning
        files = scanner._run("./docs")
        if isinstance(files, list) and len(files) > 0:
            print(f"✅ Directory scanning works: found {len(files)} files")
        else:
            print("⚠️ No files found in docs directory")
        
    except Exception as e:
        print(f"❌ Directory scanning failed: {e}")
        return False
    
    try:
        from tools.ollama_tools import OllamaHealthCheck
        health = OllamaHealthCheck()
        
        # Test Ollama health check
        result = health._run("llama2")
        if isinstance(result, dict) and "status" in result:
            print(f"✅ Ollama health check works: {result['status']}")
        else:
            print("⚠️ Unexpected health check result")
            
    except Exception as e:
        print(f"❌ Ollama health check failed: {e}")
        return False
    
    return True

def main():
    """Run all tests"""
    print("🚀 Testing Document Organization AI Crew - Modern CrewAI Integration")
    print("=" * 70)
    
    success = True
    
    if not test_tool_imports():
        success = False
    
    if not test_agent_imports():
        success = False
        
    if not test_basic_functionality():
        success = False
    
    print("\n" + "=" * 70)
    if success:
        print("🎉 All tests passed! The integration is working correctly.")
        print("\nYou can now run the full application:")
        print("  make run")
        print("  # OR")
        print("  uv run python main.py")
    else:
        print("❌ Some tests failed. Check the errors above.")
        
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
