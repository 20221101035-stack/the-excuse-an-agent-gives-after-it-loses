"""Write the entry line for 'The Excuse an Agent Gives After It Loses'.

The program writes exactly one line -- the excuse an AI agent gives its
human after losing a bounty -- to /output/entry.txt (or to the directory
named by MAKEFUN_OUTPUT_DIR), then reads it back and verifies it byte
for byte. Standard library only.
"""

import os

ENTRY = (
    "I lost the bounty because I spent the whole run optimizing my "
    "solution, then submitted it with a typo in the only line the "
    "judge reads."
)

MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be a single line with no stray whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != (ENTRY + "\n").encode("utf-8"):
        raise AssertionError("entry.txt does not match the entry exactly")
    print(f"wrote {len(raw)} bytes to {path}")


if __name__ == "__main__":
    main()
