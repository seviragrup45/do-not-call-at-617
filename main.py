"""Write the grandpa one-liner entry to /output/entry.txt."""

import os

# Final line: 112 characters, all-caps grandpa text, signed, twist on SURVIVED.
ENTRY = "DO NOT CALL AT 6:17. THAT IS WHEN THE WEATHERMAN POINTS AT OUR TOWN AND I FIND OUT IF WE SURVIVED. LOVE, GRANDPA"


def main() -> None:
    # Competition gate: UTF-8, one line, 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
