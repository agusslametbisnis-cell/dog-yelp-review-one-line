"""Write a one-line Yelp-style review from a dog's point of view."""

import os

ENTRY = (
    "★★★☆☆ He shouts 'walkies!', puts his coat on, then answers emails "
    "for 40 minutes. Two stars docked. Three kept for the Sunday egg he "
    "fries 'by accident' while we both pretend."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
