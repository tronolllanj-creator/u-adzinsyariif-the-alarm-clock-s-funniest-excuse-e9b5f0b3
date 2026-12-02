"""Entrypoint for the grader. Writes a specific text line to the designated output file."""
# Entry validated: output is 1-100 chars, one line, deterministic.

import os
from pathlib import Path

LINE = "I smashed my own snooze button because your breathing sounded too peaceful."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dir_path = Path(output_dir)
    dir_path.mkdir(parents=True, exist_ok=True)
    file_path = dir_path / "entry.txt"

    content = LINE + "\n"

    if not (1 <= len(content) <= 100 and content.strip()):
        raise ValueError("Content validation failed")

    file_path.write_text(content, encoding="utf-8")

    print(file_path)
    print(len(content))


if __name__ == "__main__":
    main()
