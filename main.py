"""Entry for the make.fun bounty: Your Pillow Texts You at Midnight.

One jealous midnight text from a pillow that has stayed loyal, and flat.
"""

import os

ENTRY = (
    "I saw you hugging the spare pillow, "
    "and I have been flat for you for six years."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
