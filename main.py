"""Write the entry text for the phone-battery competition."""

import os

ENTRY = (
    "I'm at 3% because you read 214 comments on a post "
    "you already hated, before breakfast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
