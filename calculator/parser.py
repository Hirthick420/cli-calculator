from typing import Tuple
_COMMANDS = {"add", "sub", "mul", "div"}
_SPECIAL = {"help", "quit", "exit", "q"}

def parse(line: str) -> Tuple[str, float, float]:
    if line is None:
        raise ValueError("No input provided")
    tokens = line.strip().split()
    if not tokens:
        raise ValueError("Empty input. Try 'help'.")
    head = tokens[0].lower()
    if head in _SPECIAL:
        return (head, 0.0, 0.0)
    if head not in _COMMANDS:
        raise ValueError(f"Unknown operation: {head}. Use add|sub|mul|div.")
    if len(tokens) != 3:
        raise ValueError("Expected: <op> <number> <number> (e.g., 'add 2 3').")
    try:
        a = float(tokens[1]); b = float(tokens[2])
    except ValueError:
        raise ValueError("Operands must be numbers.")
    return (head, a, b)
