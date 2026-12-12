import os

LINE = (
    "Sorry I dropped at 99% with 7 seconds left on your 4.8GB update: "
    "31 devices, the neighbour's microwave, and my blinking red light "
    "held a vote, and you lost 32-0."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
