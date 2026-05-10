"""MiMo DocForge - Codebase Scanner for Documentation Generation"""

import os
from pathlib import Path
from typing import Dict, List, Any
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class DocSource:
    file_path: str
    language: str
    docstrings: List[str]
    comments: List[str]
    functions: List[Dict[str, str]]
    classes: List[Dict[str, str]]
    tokens_estimate: int


class CodebaseScanner:
    """Scan codebases to extract documentation-relevant content."""
    
    EXTENSIONS = {'.py': 'python', '.js': 'javascript', '.ts': 'typescript', 
                  '.java': 'java', '.go': 'go', '.rs': 'rust'}
    
    def __init__(self, demo: bool = True):
        self.demo = demo
        self.total_tokens = 0
    
    def scan(self, path: str) -> Dict[str, Any]:
        """Scan codebase for documentation sources."""
        sources = []
        total_lines = 0
        
        for root, _, files in os.walk(path):
            if any(skip in root for skip in ['node_modules', '.git', '__pycache__', 'venv']):
                continue
            for f in files:
                ext = Path(f).suffix
                if ext in self.EXTENSIONS:
                    filepath = os.path.join(root, f)
                    try:
                        with open(filepath, 'r', errors='ignore') as fh:
                            content = fh.read()
                            lines = len(content.split('\n'))
                            total_lines += lines
                            tokens = lines * 5
                            self.total_tokens += tokens
                            sources.append(DocSource(
                                file_path=filepath,
                                language=self.EXTENSIONS[ext],
                                docstrings=self._extract_docstrings(content),
                                comments=self._extract_comments(content),
                                functions=self._extract_functions(content),
                                classes=self._extract_classes(content),
                                tokens_estimate=tokens
                            ))
                    except (PermissionError, UnicodeDecodeError):
                        continue
        
        return {
            'total_files': len(sources),
            'total_lines': total_lines,
            'total_tokens': self.total_tokens,
            'sources': [asdict(s) for s in sources[:10]]
        }
    
    def _extract_docstrings(self, content: str) -> List[str]:
        import re
        return re.findall(r'"""(.*?)"""', content, re.DOTALL)[:5]
    
    def _extract_comments(self, content: str) -> List[str]:
        return [l.strip() for l in content.split('\n') if l.strip().startswith('#')][:10]
    
    def _extract_functions(self, content: str) -> List[Dict[str, str]]:
        import re
        funcs = re.findall(r'def\s+(\w+)\s*\((.*?)\)', content)
        return [{'name': n, 'args': a} for n, a in funcs[:10]]
    
    def _extract_classes(self, content: str) -> List[Dict[str, str]]:
        import re
        classes = re.findall(r'class\s+(\w+)(?:\((.*?)\))?:', content)
        return [{'name': n, 'bases': b or ''} for n, b in classes[:5]]
