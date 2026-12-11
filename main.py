"""Write a one-line Yelp-style review from a dog's point of view."""

import os

ENTRY = (
    "★★★☆☆ Shouts 'walkies!', coat on, then 40 minutes of emails while "
    "I sit dressed for a life we no longer lead. Two stars docked; three "
    "kept for the Sunday egg he fries 'by accident'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
