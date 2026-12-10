import os

LINE = (
    "Four billion years of twice-daily tides and free night lighting — "
    "you visited six times, left footprints, and stopped calling."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
