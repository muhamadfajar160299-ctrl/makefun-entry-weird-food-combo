"""Carry the food-combo defense into the grader's output folder."""

import os
from pathlib import Path


def _load():
    root = Path(__file__).parent.resolve()
    return (root / "entry.txt").read_bytes()


def _store(blob):
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    out = target_dir / "entry.txt"
    with open(out, "wb") as handle:
        handle.write(blob)
    os.chmod(out, 0o644)


def main():
    _store(_load())


if __name__ == "__main__":
    main()
