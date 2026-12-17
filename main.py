"""The funniest three-word production outage alert, for a make.fun bounty.

Form check: exactly three words before the parenthesis ("Rollback Also
Broke"), then the reason that makes it worse: the backup was never a backup.
Every on-call engineer has lived some version of this screenshot.
"""
import os

ENTRY = "Rollback Also Broke (the backup, it turns out, was a screenshot of the database)"


def main() -> None:
    # Bounty gate: one line, at most 140 characters, three-word alert first.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert len(ENTRY.split(" (")[0].split()) == 3
    assert ENTRY.endswith(")")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
