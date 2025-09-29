# CLI Calculator (WSL + PyTest + 100% Coverage + GitHub Actions)

A tiny command-line calculator with a REPL, clean separation of concerns, full tests, and CI enforcing **100% coverage**.

## Features
- REPL with `help` and `quit`/`exit`/`q`
- Operations: `add`, `sub`, `mul`, `div`
- Clear input validation and friendly error messages
- Unit + parameterized tests for logic and parser, integration tests for REPL
- Coverage gate at 100% (local and CI)

## Quickstart (WSL)
```bash
# 1) Create / activate venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip

# 2) Install deps and package (editable)
pip install -r requirements.txt
pip install -e .

# 3) Run tests (must be 100% coverage)
pytest

# 4) Start the REPL
python -m calculator.cli
