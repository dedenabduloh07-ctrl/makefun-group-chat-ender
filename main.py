"""Entry for the make.fun bounty: The One Reply That Ends Any Group-Chat Argument.

One message meant to stop a heated group chat cold. It names what the
thread has become (an argument about the argument), gives everyone a
face-saving laugh, and redirects the energy into a race to post an
actual solution, with snacks as the stakes for everyone else.

Writes the text to /output/entry.txt (or ./output/entry.txt when
/output does not exist, for local reproduction). Standard library only.
"""
from pathlib import Path

TEXT = (
    "Pause. We're now arguing about the argument, and the original problem is "
    "enjoying the show. Last person to type an actual solution wins; everyone else owes snacks."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "gate: entry.txt is 1 to 280 characters"
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
