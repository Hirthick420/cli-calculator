import pytest
from calculator.parser import parse

def test_parse_valid():
    assert parse("add 2 3") == ("add", 2.0, 3.0)
    assert parse("   mul   3   2   ") == ("mul", 3.0, 2.0)

def test_parse_special():
    for cmd in ("help", "quit", "exit", "q"):
        assert parse(cmd)[0] == cmd

@pytest.mark.parametrize("bad", ["", "    ", None])
def test_parse_empty_or_none(bad):
    with pytest.raises(ValueError):
        parse(bad)  # type: ignore[arg-type]

def test_parse_unknown_op():
    with pytest.raises(ValueError) as e:
        parse("pow 2 3")
    assert "Unknown operation" in str(e.value)

def test_parse_wrong_arity():
    with pytest.raises(ValueError):
        parse("add 1")

def test_parse_nonnumeric():
    with pytest.raises(ValueError) as e:
        parse("add a b")
    assert "Operands must be numbers." in str(e.value)
