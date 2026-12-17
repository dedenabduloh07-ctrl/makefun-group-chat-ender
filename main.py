"""Entry for the make.fun bounty: The One Reply That Ends Any Group-Chat Argument.

Writes the judged text to /output/entry.txt (or ./output/entry.txt
when /output does not exist, for local reproduction).
"""
from pathlib import Path

TEXT = "Pause. We're now arguing about the argument, and the original problem is enjoying the show. Last person to type an actual solution wins; everyone else owes snacks."


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
