"""Day Seven Will: one text from a houseplant left unwatered for a week."""
import os
from pathlib import Path

OPENING = "Day 7 without water: I've updated my will,"
BEQUEST = "the cactus gets the sunny spot,"
PUNCHLINE = "and you get one (1) dramatic leaf on your pillow."
MAX_CHARS = 160


def build_line() -> str:
    line = f"{OPENING} {BEQUEST} {PUNCHLINE}"
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line != line.strip() or "  " in line or "\t" in line:
        raise ValueError("line must not contain stray whitespace")
    return line


def main() -> None:
    line = build_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != line:
        raise RuntimeError("read-back verification failed")
    print(written)
    print(f"chars={len(written)} words={len(written.split())}")


if __name__ == "__main__":
    main()
