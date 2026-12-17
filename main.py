"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""
import os

LINE = "3 min hands-on: 100g coarse coffee (breadcrumb-size) + 700g room-temp water. Stir 10s, cover, steep 18h in fridge, paper-filter. Dilute 1:1. Secret: never squeeze grounds."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
