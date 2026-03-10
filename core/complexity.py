import ast
from typing import List, Dict, Any
from .rules.nested_loops import NestedLoopRule
from .rules.expensive_lookups import ExpensiveLookupRule
from .rules.recursion import RecursionRule

class ComplexityEngine:
    """
    Runs AST nodes through all registered vulnerability rules and aggregates findings.
    """
    def __init__(self):
        self.rules = [
            NestedLoopRule(),
            ExpensiveLookupRule(),
            RecursionRule()
        ]

    def analyze(self, ast_dict: Dict[str, ast.AST]) -> List[Dict[str, Any]]:
        """
        Analyzes the given AST dictionary and returns a list of vulnerability findings.
        """
        all_findings = []
        for file_path, tree in ast_dict.items():
            for rule in self.rules:
                rule.reset()
                rule.visit(tree)
                for finding in rule.findings:
                    finding["file"] = file_path
                    all_findings.append(finding)
        return all_findings
