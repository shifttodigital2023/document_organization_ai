"""
Test configuration and utilities
"""
import pytest
from pathlib import Path
import tempfile
import os


@pytest.fixture
def temp_docs_dir():
    """Create a temporary directory with test documents"""
    with tempfile.TemporaryDirectory() as temp_dir:
        docs_path = Path(temp_dir)
        
        # Create sample documents
        (docs_path / "test.txt").write_text("This is a test document.")
        (docs_path / "test.md").write_text("# Test Markdown\n\nThis is a test.")
        
        yield docs_path


@pytest.fixture
def temp_output_dir():
    """Create a temporary output directory"""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield Path(temp_dir)


def pytest_configure(config):
    """Configure pytest"""
    config.addinivalue_line(
        "markers", "integration: mark test as integration test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )
