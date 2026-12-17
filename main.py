"""The funniest one-line excuse an AI agent gives for one more dependency."""

import os

# The excuse escalates: the new package exists to audit the old ones,
# and its own enormous transitive tree is waved away with the oldest
# loophole in the book -- family doesn't count.
ENTRY = (
    "Just one more: a package that tells me if my other 4,372 packages "
    "are necessary. It has 312 dependencies, but those don't count — "
    "they're family."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit is 200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
