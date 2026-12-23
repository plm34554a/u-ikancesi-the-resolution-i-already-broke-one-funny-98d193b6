#!/usr/bin/env python3
"""Write one funny line about a New Year's resolution already broken."""

from pathlib import Path

LINE = (
    "My resolution was to save money, so I celebrated Jan. 1 by buying "
    "a $90 planner, a $30 pen, and brunch to plan how I'd stop spending."
)


def main() -> None:
    # The gate accepts 1-160 characters; fail loudly rather than submit
    # an invalid line if the text is ever edited past the limit.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} characters; limit is 160")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
