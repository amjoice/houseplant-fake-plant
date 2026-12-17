"""Houseplant's one-line complaint: the text it sends after a week unwatered.

Writes the single line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

LINE = (
    "You watered the fake plant on Tuesday. "
    "I've had seven dry days to think about that."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
