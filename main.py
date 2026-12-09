"""Write the cat's one-line review of its human's life choices."""

import os

# The verdict covers his hours, his money and his relationship; the cat
# only cares that the sunbeam survived the upgrade.
ENTRY = (
    "Two stars: he works late for a bigger apartment, then spends "
    "weekends apologising to the woman he ignored in it. "
    "I sleep in the sunbeam in both."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be blank"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
