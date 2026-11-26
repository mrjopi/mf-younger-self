"""Entry for make.fun "One Line to Your Younger Self" (u-boothlord-one-line-to-your-younger-self-22e97f76).

Writes the single entry line to /output/entry.txt.
The line is the whole entry: one line, under the contest's character limit.
"""
import os

LINE = 'Buy the bitcoin, skip the haircut, and call your grandmother — she is the only deadline that matters.'

def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
