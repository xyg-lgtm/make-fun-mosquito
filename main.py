from pathlib import Path
import sys


def main():
    entry = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    print("The Mosquito That Found You at 3 A.M.: One Line")
    print("A bedtime story with wings")
    print(entry, end="")

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(entry, encoding="utf-8")
    except OSError as error:
        print(f"Warning: Could not write {output}: {error}", file=sys.stderr)


if __name__ == "__main__":
    main()
