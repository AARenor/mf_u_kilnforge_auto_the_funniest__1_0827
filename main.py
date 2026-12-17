"""Write one short make.fun entry text."""

import os
import sys
from pathlib import Path

TEXT = "Quorum Went Home (the other nodes left at six)"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        output_dir = os.environ["OUTPUT_DIR"]
    else:
        output_dir = "/output"
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
