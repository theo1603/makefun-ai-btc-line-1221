"""Write one line calling AI stocks vs Bitcoin over the next 12 months."""

import os

LINE = (
    "Bitcoin will outperform AI stocks over the next 12 months: every AI "
    "breakthrough invites a cheaper rival, but none can mint a 21,000,001st Bitcoin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
