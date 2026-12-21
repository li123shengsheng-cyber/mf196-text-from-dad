"""Text From Dad — writes one dad-style text reply to /output/entry.txt."""

import os

LINE = (
    "I'm not a taxi. But for $5 gas money and a 5-star review, "
    "I'll make an exception. Pickup's the driveway. Driver accepts snacks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
