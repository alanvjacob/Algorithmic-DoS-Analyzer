import ast
from .nested_loops import BaseRule

class ExpensiveLookupRule(BaseRule):
    """
    Detects expensive lookups inside loops, such as `item in list_var`.
    Using sets or dicts for `in` checks is O(1), but lists is O(N).
    Inside an O(N) loop, this becomes O(N^2).
    """
    def __init__(self):
        super().__init__()
        self.in_loop = False

    def _visit_loop(self, node):
        old_in_loop = self.in_loop
        self.in_loop = True
        self.generic_visit(node)
        self.in_loop = old_in_loop

    def visit_For(self, node):
        self._visit_loop(node)

    def visit_While(self, node):
        self._visit_loop(node)

    def visit_Compare(self, node):
        if self.in_loop:
            for op, comparator in zip(node.ops, node.comparators):
                if isinstance(op, ast.In):
                    # Rough heuristic: if comparator is just a Name, we don't know its type for sure,
                    # but if it's a list literal, it's definitely expensive.
                    if isinstance(comparator, ast.List):
                        target_type = "list literal"
                    elif isinstance(comparator, ast.Name):
                        target_type = f"variable '{comparator.id}'"
                    else:
                        target_type = "expression"
                        
                    self.findings.append({
                        "rule": "ExpensiveLookup",
                        "function": self.current_function or "<module>",
                        "line": node.lineno,
                        "message": f"Potential O(N) lookup (`in`) inside a loop on {target_type}. Consider using a set or dict instead for O(1) lookups to avoid O(N^2) overall complexity.",
                        "severity": "Medium"
                    })
        self.generic_visit(node)
