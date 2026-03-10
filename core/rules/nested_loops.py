import ast
from typing import List, Dict, Any

class BaseRule(ast.NodeVisitor):
    def __init__(self):
        self.findings = []
        self.current_function = None

    def visit_FunctionDef(self, node):
        self.current_function = node.name
        self.generic_visit(node)
        self.current_function = None

    def visit_AsyncFunctionDef(self, node):
        self.current_function = node.name
        self.generic_visit(node)
        self.current_function = None

    def reset(self):
        self.findings = []

class NestedLoopRule(BaseRule):
    """
    Detects nested loops, which typically indicate O(N^2) or worse time complexity.
    """
    def __init__(self):
        super().__init__()
        self.loop_depth = 0
        self.max_depth = 0
    
    def _visit_loop(self, node):
        self.loop_depth += 1
        if self.loop_depth > 1:
            # We found a nested loop
            self.findings.append({
                "rule": "NestedLoop",
                "function": self.current_function or "<module>",
                "line": node.lineno,
                "depth": self.loop_depth,
                "message": f"Nested loop detected at depth {self.loop_depth}. May lead to O(N^{self.loop_depth}) complexity.",
                "severity": "High" if self.loop_depth >= 3 else "Medium"
            })
        
        self.generic_visit(node)
        self.loop_depth -= 1

    def visit_For(self, node):
        self._visit_loop(node)

    def visit_AsyncFor(self, node):
        self._visit_loop(node)

    def visit_While(self, node):
        self._visit_loop(node)
