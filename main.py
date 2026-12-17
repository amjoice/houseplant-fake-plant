import os
from pathlib import Path


COMPLAINT = (
    "You watered the fake plant on Tuesday. "
    "I've had seven dry days to think about that."
)


def resolve_output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def write_entry():
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(COMPLAINT)
        handle.write("\n")
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()
