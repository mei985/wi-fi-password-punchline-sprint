"""Wi-Fi Password Punchline Sprint entry.

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it. Deterministic, no network,
no input, no extra dependencies.
"""

import os

ENTRY = "The Wi-Fi password is taped under the router, which is locked in the closet \u2014 and the closet code is the Wi-Fi password."


def build_entry():
    """Return the single entry line."""
    return ENTRY


def validate_entry(entry):
    """Hard gate: the entry must be 1 to 140 characters."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(entry)
        )
    return entry


def main():
    entry = validate_entry(build_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt".rsplit("/", 1)[0])
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
