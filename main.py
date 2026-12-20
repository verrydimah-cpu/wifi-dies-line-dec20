import os

LINE = (
    "When the Wi-Fi dies, I finally go outside and touch grass — "
    "specifically the patch by my neighbor's window, where their signal is strongest."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
