"""One-line entry for make.fun bounty
u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be
(The Friday Ship Lie-Off).

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only; no network.
Deterministic: the same bytes on every run.
"""

import os

LINE = "The tests pass on my machine, the rollback plan is me with coffee, and it's only Friday — ship it, we'll fix it Monday."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
