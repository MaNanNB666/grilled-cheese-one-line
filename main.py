"""Grilled-cheese entry: print it, then mirror to /output."""
import os

TEXT = "Mayo outside, cheddar+Gruyère+Dijon inside, lid on, low 3 min a side: crisp crust, molten centre, no burn."


def main() -> None:
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
