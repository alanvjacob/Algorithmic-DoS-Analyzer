# Algorithmic Complexity DoS Analyzer

A static analysis tool designed to scan Python codebases and identify inefficient algorithm and data structure implementations. By finding these inefficiencies (like O(N^2) nested loops where user input controls iterations, or improper use of arrays instead of hash maps for lookups), the tool highlights areas vulnerable to Algorithmic DoS (Denial of Service) attacks.

This project bridges advanced algorithm knowledge with cybersecurity by focusing on performance-based attacks.

## Features
- **Nested Loop Detection**: Identifies deeply nested loops that can lead to O(N^2) or O(N^3) time complexity.
- **Expensive Lookup Detection**: Finds O(N) lookup operations inside loops (e.g., `in` on lists), which can create hidden O(N^2) complexities.
- **Recursion Detection**: Flags potentially unbounded recursive function calls that can exhaust the call stack.
- **Complexity Heuristics Engine**: Evaluates findings and generates Big-O complexity estimates based on the Abstract Syntax Tree (AST).
- **Rich Reporting**: Outputs a beautifully formatted terminal report (via the `rich` library) detailing the vulnerabilities and theoretical exploit scenarios. JSON output is also supported.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/alanvjacob/Algorithmic-DoS-Analyzer.git
   cd Algorithmic-DoS-Analyzer
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the analyzer against a target Python file or directory:

```bash
python main.py <path_to_target>
```

Example scanning the provided vulnerable test application:
```bash
python main.py tests/vulnerable_app.py
```

To output the results in JSON format:
```bash
python main.py tests/vulnerable_app.py --format json
```

## How It Works
The analyzer utilizes Python's built-in `ast` module to safely parse source files into an Abstract Syntax Tree without executing the code. The `ComplexityEngine` then evaluates the AST using multiple vulnerability detection rules. If flaws are found, the `ReportGenerator` formats the exact lines, functions, and severity, offering a description of how an attacker might exploit the inefficiency to crash the server or spike CPU usage to 100%.

## Disclaimer
This tool is intended for educational purposes and authorized security research only. Do not use this tool on codebases you do not have permission to analyze.
