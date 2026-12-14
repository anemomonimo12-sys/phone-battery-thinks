import os

ENTRY = "3% left, and you spent me watching a stranger restock a fridge at 1 a.m. Bold use of a dying witness."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
