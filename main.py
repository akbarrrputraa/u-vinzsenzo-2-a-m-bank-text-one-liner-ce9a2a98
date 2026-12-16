import os

TEXT = (
    "2:07 AM: It's your checking account. You bought a $312 karaoke "
    "machine; balance $41.03. Rent's due Friday, so start rehearsing - "
    "hope your landlord takes ABBA covers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
