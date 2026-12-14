"""Write the One Line to Your Boss entry to /output/entry.txt."""
import os

# The line is built from short pieces so the file stays easy to read.
PARTS = [
    "Per my last email, your 'quick question'",
    "at 6:47 p.m. on Friday now has a calendar invite,",
    "a ticket, and a small, well-documented grudge.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 200, "entry must be 1 to 200 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
