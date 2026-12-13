"""Write the product review line to the output directory."""
import os
import sys
import re

LINE = "It stepped on a Lego in the dark and the system failed to mute the scream, 1 star."

def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("Line is only whitespace")

    if line.count("\n") > 1 or line.endswith("\n"):
        raise ValueError("Line must be exactly one line without trailing newline")

    if len(line) > 180:
        raise ValueError("Line exceeds 180 characters")

    if len(line.split()) > 25:
        raise ValueError("Line exceeds 25 words")

    pattern = r"[,\s]+[1-5] stars?\.?$"
    if not re.search(pattern, line):
        raise ValueError("Line must end with a star rating")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    validate(LINE)
    
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    if os.path.abspath(output_dir) != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except Exception:
            pass

    char_count = len(LINE) + 1
    print(f"{output_path} ({char_count} chars, gate 180)")

if __name__ == "__main__":
    main()
