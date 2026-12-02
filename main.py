"""Drama Queen Houseplant — entry program.

Writes a single dramatic line in the voice of a neglected
houseplant (1-140 characters) to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``.
Deterministic: the same line is written on every run. Only the
Python standard library is used, and the program writes only into
the output directory given by the MAKEFUN_OUTPUT_DIR environment
variable (falling back to /output).
"""

import os

ENTRY = "I turned sunlight into oxygen for you for three whole years, and you repay me by watering the plastic plant first. The plastic one."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
