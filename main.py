import os

ENTRY = (
    "To whoever left two drops: your generosity has been noted, laminated, "
    "and filed under 'crimes against 9 a.m.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
