"""Sincerely Not Sorry: A Housecat's One-Line Apology — entry program.

Writes one single shameless sentence — the apology a housecat gives after
knocking a full cup of coffee onto a keyboard, with no genuine regret
anywhere in it — to /output/entry.txt (1-200 characters, UTF-8).
"""

import os

LINE = (
    "Sorry, but your keyboard kept blinking at me like a tiny disco, "
    "so I baptised it in coffee; honestly, it has never looked happier."
)

OUT = "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and LINE.strip(), "line must be non-blank"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {OUT}: {len(LINE)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
