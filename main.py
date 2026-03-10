import argparse
import sys
import json
from pathlib import Path
from rich.console import Console
from rich.panel import Panel

from core.parser import CodeParser
from core.complexity import ComplexityEngine
from reporting.generator import ReportGenerator

console = Console()

def print_banner():
    banner = """
    [bold red]AlgoDoS Analyzer[/bold red]
    [cyan]Algorithmic Complexity & Denial of Service Vulnerability Scanner[/cyan]
    """
    console.print(Panel(banner, border_style="red"))

def main():
    parser = argparse.ArgumentParser(description="Scan Python code for Algorithmic DoS vulnerabilities.")
    parser.add_argument("target", help="File or directory to scan.")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="Output format.")
    
    args = parser.parse_args()
    target_path = Path(args.target)
    
    if args.format != "json":
        print_banner()
    
    if not target_path.exists():
        console.print(f"[bold red]Error:[/] Target path '{target_path}' does not exist.")
        sys.exit(1)
        
    if args.format != "json":
        console.print(f"[bold yellow]Scanning target:[/] {target_path}")
    
    # 1. Parse code into AST
    parser_module = CodeParser(str(target_path))
    ast_dict = parser_module.analyze_target()
    
    # 2. Run Complexity Engine
    engine = ComplexityEngine()
    findings = engine.analyze(ast_dict)
    
    # 3. Generate Report
    if args.format != "json":
        console.print("\n[bold green]Scan complete![/]")
        
    reporter = ReportGenerator(findings)
    if args.format == "json":
        reporter.generate_json_report()
    else:
        reporter.generate_text_report()

if __name__ == "__main__":
    main()
