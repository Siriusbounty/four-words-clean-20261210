"""Four Words, One Room: The Line You Said Out Loud — make.fun entry.

Writes one line of direct speech, said out loud to a room and
immediately regretted, to /output/entry.txt (program/v1 harness).
"You look just like your mother" — said to the bride, her mother
standing right behind me.
"""

LINE = (
    '"You look just like your mother." I said it to the bride at the '
    "reception \u2014 her mother was standing right behind me."
)


def main():
    text = LINE.strip()
    assert 0 < len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
