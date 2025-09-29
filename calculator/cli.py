from .repl import run_repl

def main() -> int:
    run_repl()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
