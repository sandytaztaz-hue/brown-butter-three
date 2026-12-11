"""Write a one-line smashed-potato recipe: crisp, garlicky, and bistro-golden."""

import os
from pathlib import Path


LINE = (
    "Boil 700g potatoes 15 min, smash flat, crisp 6 min a side in butter, "
    "4 sliced garlic cloves in last minute: shattering edges, creamy cores, "
    "bistro-golden."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
