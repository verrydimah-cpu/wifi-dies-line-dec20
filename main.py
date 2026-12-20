import os

LINE = (
    "When the Wi-Fi dies, I post my thoughts on sticky notes by the fridge, "
    "inventing social media for an audience of whoever needs milk."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
