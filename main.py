"""One-line grilled cheese: mayo crust, two cheeses, low and lidded."""

from pathlib import Path

RECIPE = "Mayo outside, cheddar+Gruyère+Dijon inside, lid on, low 3 min a side: crisp crust, molten centre, no burn."


def main() -> None:
    print(RECIPE, flush=True)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(RECIPE + "\n", encoding="utf-8")
    except OSError:
        pass  # stdout is the serving plate


if __name__ == "__main__":
    main()
