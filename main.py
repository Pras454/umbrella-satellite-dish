"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse."""

import os

LINE = (
    "In my defense, a hundred drizzles never sent a sideways gust to "
    "turn me into a satellite dish at the crosswalk while you sprinted "
    "for the bus like I came with storm insurance."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
