import ast
from .nested_loops import BaseRule

class RecursionRule(BaseRule):
    """
    Detects recursive function calls. Unbounded recursion can cause O(N) memory
    exhaustion or stack overflow (RecursionError in Python).
    """
    def __init__(self):
        super().__init__()

    def visit_Call(self, node):
        if self.current_function:
            if isinstance(node.func, ast.Name):
                if node.func.id == self.current_function:
                    self.findings.append({
                        "rule": "UnboundedRecursion",
                        "function": self.current_function,
                        "line": node.lineno,
                        "message": f"Recursive call to '{self.current_function}' detected. Ensure there is a strong base case. An attacker might provide deep input to cause a RecursionError (DoS).",
                        "severity": "Medium"
                    })
        self.generic_visit(node)
