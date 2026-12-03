import os
import sys

"""
# Entry validated: output is 1-100 chars, one line, deterministic.
Writes the alarm clock's excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
The excuse: "My internal clock quit; it's now a freelance timer for microwave burritos."
"""

def main() -> int:
    LINE = "My internal clock quit; it's now a freelance timer for microwave burritos."
    content = LINE + "\n"
    
    # Validate: 1-100 chars including newline, not only whitespace
    if not (1 <= len(content) <= 100 and content.strip()):
        raise ValueError("content must be 1-100 chars including newline and not only whitespace")
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"{output_path} {len(content)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
