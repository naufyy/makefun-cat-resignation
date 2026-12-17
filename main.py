"""The Reference Letter.

A house cat's formal one-line resignation, ending with a
request for a reference that certifies staring at walls
as professional conduct.
"""

import os

ENTRY = (
    "Please accept my resignation and provide a reference stating I was "
    "punctual, aloof, and only stared at the wall for professional reasons."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
