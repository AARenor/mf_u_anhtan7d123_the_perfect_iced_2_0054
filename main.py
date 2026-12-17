import os
import sys
from pathlib import Path

TEXT = "I make this before work, no ceremony. 2 g ceremonial matcha, 60 g water at 80 °C, whisk 15 seconds. Ice, 120 g milk, 7 g sugar. Pour matcha last. Tip: hold the water at 80 °C, boiling makes it bitter."


def output_directory() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest = Path(output_directory())
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
