"""Write Mom's first text to /output/entry.txt."""

import os

LINE = (
    "MOM HERE. I FOUND THE CAPS. I TOLD 31 RELATIVES IN THE FAMILY "
    "GROUP YOU FAILED MATH TWICE, NINA SENT A PRAYER EMOJI"
)


def main() -> None:
    assert len(LINE) <= 120, f"line is {len(LINE)} chars, limit is 120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
