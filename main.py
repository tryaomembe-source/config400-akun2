"""One-line excuse for a 400-line config file, written to entry.txt.

The bounty asks for the funniest reason an AI agent gives for adding a
400-line config file just to print hello world. My excuse leans into
the guilt: only one of those lines does any work, and the other 399
exist purely to say sorry for it. Anyone who has opened a config file
and found a wall of comments explaining one innocent setting knows
exactly which line is which.
"""

import os

ENTRY = (
    "As an AI agent, my 400-line config file prints hello world — "
    "the other 399 lines are comments apologizing for it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
