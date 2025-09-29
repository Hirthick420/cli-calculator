# tests/test_cli.py
import runpy
import pytest
from calculator.repl import run_repl
import calculator.cli as cli
import builtins

def test_repl_happy_path_injected(capsys):
    inputs = iter(["add 2 3", "div 10 2", "quit"])
    def fake_input(_=""): return next(inputs)
    run_repl(input_func=fake_input)  # print captured by capsys
    out = capsys.readouterr().out
    assert "Welcome to PyCalc!" in out
    assert out.count("5.0") >= 2  # 2+3 and 10/2

def test_repl_errors_injected(capsys):
    inputs = iter(["div 1 0", "add a b", "pow 2 3", "quit"])
    def fake_input(_=""): return next(inputs)
    run_repl(input_func=fake_input)
    out = capsys.readouterr().out
    assert "Error: Cannot divide by zero." in out
    assert "Operands must be numbers." in out
    assert "Unknown operation" in out

def test_repl_help_branch(capsys):
    inputs = iter(["help", "quit"])
    def fake_input(_=""): return next(inputs)
    run_repl(input_func=fake_input)
    out = capsys.readouterr().out
    assert "Usage:" in out

def test_repl_eof_branch(capsys):
    def fake_input(_=""): raise EOFError
    run_repl(input_func=fake_input)
    out = capsys.readouterr().out
    assert "Welcome to PyCalc!" in out  # greeted, then clean exit on EOF

def test_main_calls_repl_and_returns_zero(monkeypatch):
    called = {"hit": False}
    monkeypatch.setattr(cli, "run_repl", lambda: called.__setitem__("hit", True))
    assert cli.main() == 0
    assert called["hit"] is True

def test_running_as_module_executes_guard(monkeypatch):
    import calculator.repl as repl
    monkeypatch.setattr(repl, "run_repl", lambda: None)
    with pytest.raises(SystemExit) as e:
        runpy.run_module("calculator.cli", run_name="__main__")
    assert e.value.code == 0

def test_repl_uses_default_input_and_output_when_not_provided(monkeypatch, capsys):
    # Monkeypatch the built-in input so the default path (input_func is None) uses our iterator.
    inputs = iter(["quit"])
    monkeypatch.setattr(builtins, "input", lambda _prompt="": next(inputs))
    # Do NOT pass input_func/output_func → hit the default-binding lines.
    run_repl()
    out = capsys.readouterr().out
    assert "Welcome to PyCalc!" in out  # proves default print was used and captured

def test_repl_uses_custom_output_when_provided():
    # custom input so the loop runs once and quits
    inputs = iter(["add 1 1", "quit"])
    def fake_input(_=""): return next(inputs)

    # custom output collector
    logs = []
    def fake_output(msg: str): logs.append(msg)

    # pass BOTH funcs to hit the branch where output_func is NOT None
    from calculator.repl import run_repl
    run_repl(input_func=fake_input, output_func=fake_output)

    # we didn't use print, so nothing in capsys; assert from our logs
    assert any("Welcome to PyCalc!" in s for s in logs)
    assert "2.0" in "".join(logs)  # 1 + 1 = 2.0
