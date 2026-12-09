"""Write the one-line commit message entry."""

from pathlib import Path

ENTRY = "refactor: rename one variable (214 files, +8,412/-8,409; no behavior changed, allegedly)"


def main() -> None:
    # Gate guard: one non-empty line within the 1-140 character limit.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY and ENTRY.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
