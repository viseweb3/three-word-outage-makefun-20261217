"""Three-word production outage alert, for a make.fun bounty."""
import os

ENTRY = 'Rollback Also Broke (the backup, it turns out, was a screenshot of the database)'


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
