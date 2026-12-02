"""Late Line, Big Laugh — one-line excuse for being late to work.

Deterministic: the same sentence is written on every run, using only
the Python standard library, with no network access.
"""

import os
from pathlib import Path

TEXT = "Sorry I'm late \u2014 my alarm clock resigned overnight, and I'm still waiting on HR to approve a replacement."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
