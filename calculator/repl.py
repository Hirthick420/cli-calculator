from typing import Callable, Optional
from .operations import add, sub, mul, div
from .parser import parse

_OPS = {"add": add, "sub": sub, "mul": mul, "div": div}

def run_repl(
    input_func: Optional[Callable[[str], str]] = None,
    output_func: Optional[Callable[[str], None]] = None,
) -> None:
    # Bind defaults at runtime, so monkeypatching builtins.input/print works.
    if input_func is None:
        input_func = input
    if output_func is None:
        output_func = print

    output_func("Welcome to PyCalc! Type 'help' for usage, 'quit' to exit.")
    while True:
        try:
            line = input_func("calc> ")
        except EOFError:
            output_func("")  # neat newline on Ctrl+D
            break
        try:
            op, a, b = parse(line)
            if op in {"quit", "exit", "q"}:
                break
            if op == "help":
                output_func("Usage: <op> <a> <b>, op in {add, sub, mul, div}. Example: 'add 2 3'")
                continue
            result = _OPS[op](a, b)
            output_func(str(result))
        except ZeroDivisionError:
            output_func("Error: Cannot divide by zero.")
        except ValueError as e:
            output_func(f"Error: {e}")
