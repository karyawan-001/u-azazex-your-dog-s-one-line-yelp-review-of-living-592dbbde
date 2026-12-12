"""Write this dog's one-line Yelp review to /output/entry.txt."""

import os

LINE = "★★★★☆ Portions generous, management erratic: walks postponed for 'one more episode,' vacuum ambushes Tuesdays — but she warms my radiator spot first and apologizes to the slipper I ate."


def main() -> None:
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
