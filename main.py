"""The Printer's Defence entry: writes the printer's one line to entry.txt."""
import os

ENTRY = "You printed your resignation letter on me at 9, then asked for 200 copies of the team photo. I chose a side."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back guard: the gate takes 1..200 UTF-8 characters, one line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and 1 <= len(written) <= 200 and "\n" not in written


if __name__ == "__main__":
    main()
