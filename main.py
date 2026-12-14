"""One late excuse, written to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late — my cat threw up in my only clean shoe, and "
    "somehow I'm still the one apologizing to her."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
