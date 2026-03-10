import ast
from pathlib import Path
from typing import List, Dict, Any, Optional

class CodeParser:
    """
    Parses Python source code into an Abstract Syntax Tree (AST).
    """
    def __init__(self, target_path: str):
        self.target_path = Path(target_path)
        
    def get_python_files(self) -> List[Path]:
        """Returns a list of all Python files in the target path."""
        if self.target_path.is_file() and self.target_path.suffix == '.py':
            return [self.target_path]
        elif self.target_path.is_dir():
            return list(self.target_path.rglob("*.py"))
        return []

    def parse_file(self, file_path: Path) -> Optional[ast.AST]:
        """Parses a single file and returns its AST."""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                source = f.read()
            return ast.parse(source, filename=str(file_path))
        except SyntaxError as e:
            print(f"Syntax error in {file_path}: {e}")
            return None
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return None
            
    def analyze_target(self) -> Dict[str, ast.AST]:
        """Parses all Python files in the target and returns a dictionary mapping paths to ASTs."""
        files = self.get_python_files()
        results = {}
        for file in files:
            tree = self.parse_file(file)
            if tree:
                results[str(file)] = tree
        return results
