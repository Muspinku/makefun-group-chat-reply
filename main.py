"""The One Reply That Ends Any Group-Chat Argument: a ruling.

Typing next becomes the punishment, so silence wins: host Christmas
for 17, pay the $214.63 dinner split, explain Bitcoin to Dad.
"""

import os

ENTRY = (
    "Ruling: whoever types next hosts Christmas for 17, pays the "
    "$214.63 dinner split, and explains Bitcoin to Dad. Court "
    "adjourned; choose wisely."
)

GATE_MAX_CHARS = 280
GATE_MAX_WORDS = 25


def check_entry() -> None:
    """Fail loudly if the ruling ever breaks the gate."""
    assert 1 <= len(ENTRY) <= GATE_MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= GATE_MAX_WORDS, len(ENTRY.split())
    assert "\n" not in ENTRY
    for punishment in ("Christmas for 17", "$214.63 dinner split",
                       "explains Bitcoin to Dad"):
        assert punishment in ENTRY, punishment
    assert ENTRY.startswith("Ruling: whoever types next")
    assert ENTRY.endswith("choose wisely.")


def main() -> None:
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    words = len(ENTRY.split())
    print(f"wrote {len(ENTRY)} characters, {words} words to {path}")


if __name__ == "__main__":
    main()
