"""Tests for MiMo DocForge Scanner"""

import pytest
from mimo_docforge.scanner import CodebaseScanner


class TestScanner:
    def test_init(self):
        scanner = CodebaseScanner(demo=True)
        assert scanner.demo is True
        assert scanner.total_tokens == 0
    
    def test_scan(self, tmp_path):
        test_file = tmp_path / "test.py"
        test_file.write_text('"""My docstring."""\ndef hello():\n    pass\n')
        
        scanner = CodebaseScanner(demo=True)
        result = scanner.scan(str(tmp_path))
        
        assert result['total_files'] == 1
        assert result['total_lines'] > 0
    
    def test_extract_docstrings(self):
        scanner = CodebaseScanner(demo=True)
        docs = scanner._extract_docstrings('"""Hello world"""')
        assert len(docs) == 1
        assert 'Hello world' in docs[0]
    
    def test_extract_functions(self):
        scanner = CodebaseScanner(demo=True)
        funcs = scanner._extract_functions('def hello(name):\n    pass')
        assert len(funcs) == 1
        assert funcs[0]['name'] == 'hello'
