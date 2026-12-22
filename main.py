"""Display the contest title and the original entry from entry.txt."""

from pathlib import Path

TITLE = "The Mosquito That Found You at 3 A.M."


def main() -> None:
    entry = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    print(TITLE, end="\n\n")
    print(entry, end="")


if __name__ == "__main__":
    main()
