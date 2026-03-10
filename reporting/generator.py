import json
from typing import List, Dict, Any
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

class ReportGenerator:
    def __init__(self, findings: List[Dict[str, Any]]):
        self.findings = findings

    def _get_severity_color(self, severity: str) -> str:
        if severity.lower() == "high":
            return "red"
        elif severity.lower() == "medium":
            return "yellow"
        elif severity.lower() == "low":
            return "green"
        return "white"

    def _get_exploit_scenario(self, rule_name: str) -> str:
        scenarios = {
            "NestedLoop": "Attacker provides a large array or triggers multiple iterations, consuming excessive CPU time leading to service degradation.",
            "ExpensiveLookup": "Attacker provides thousands of items, and the server iterates over a list for each lookup. CPU spikes to 100% processing the request.",
            "UnboundedRecursion": "Attacker provides deeply nested JSON or input exceeding the recursion limit, crashing the application thread via RecursionError."
        }
        return scenarios.get(rule_name, "Attacker abuses algorithmic inefficiency to cause resource exhaustion.")

    def generate_text_report(self):
        if not self.findings:
            console.print(Panel("[bold green]Awesome! No algorithmic complexity vulnerabilities detected.[/bold green]"))
            return

        table = Table(title="AlgoDoS Vulnerability Report", show_header=True, header_style="bold magenta")
        table.add_column("Severity", justify="center")
        table.add_column("File:Line", style="dim")
        table.add_column("Function", style="cyan")
        table.add_column("Issue", style="white")

        for f in self.findings:
            color = self._get_severity_color(f.get("severity", "Info"))
            severity = f"[{color}]{f.get('severity', 'Info')}[/{color}]"
            file_line = f"{f.get('file').split('/')[-1].split(chr(92))[-1]}:{f.get('line')}"
            func = f.get('function', '<module>')
            
            issue_text = f"{f.get('message')}\n[italic]Scenario: {self._get_exploit_scenario(f.get('rule'))}[/italic]"
            
            table.add_row(severity, file_line, func, issue_text)

        console.print(table)
        console.print(f"\n[bold]Total Findings:[/] [red]{len(self.findings)}[/red]")

    def generate_json_report(self):
        print(json.dumps(self.findings, indent=4))
