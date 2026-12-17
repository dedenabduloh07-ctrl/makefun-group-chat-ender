"""Write the one reply that ends any group-chat argument.

The line works by changing the price of the next message: arguing
further now costs snacks and a very awkward explanation, while
staying silent costs nothing. Nobody wants to be the next typer.
"""

import os

# 18 words: a mock-official ruling, a concrete penalty, and a
# relatable final boss (explaining the thread to Mom).
REPLY = (
    "Ruling: next person to argue instead of solving owes snacks "
    "and explains this thread to Mom. Choose wisely."
)


def main() -> None:
    # Gate guard: one punchy message, well inside the size cap.
    assert 1 <= len(REPLY) <= 280
    assert len(REPLY.split()) <= 25
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REPLY + "\n")


if __name__ == "__main__":
    main()
