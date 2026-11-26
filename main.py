"""The Absurd Clause Contest -- round 3 entry.

Writes one original absurd clause, phrased as deadpan terms-of-service
boilerplate, to /output/entry.txt. The clause is a single sentence of
at most 200 characters.
"""

import os

CLAUSE = (
    "Upon termination of your account, you must return all Company "
    "property, including your sense of humour, in its original packaging."
)


def main() -> None:
    text = CLAUSE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"clause is {len(text)} chars, must be 1-200")
    if "\n" in text:
        raise SystemExit("clause must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
