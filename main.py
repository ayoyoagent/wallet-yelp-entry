"""Wallet Yelp entry: writes the wallet's one-line review to /output/entry.txt."""
import os

LINE = (
    "★☆☆☆☆ He has three streaming services, two cloud storages, and one (1) "
    "dollar left for the bus. I suggested a budget once; he bought a "
    "budgeting-app subscription instead."
)


def main():
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
