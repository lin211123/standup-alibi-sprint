import os

ENTRY = "Sorry I missed standup \u2014 mine happened horizontally, in bed, with my eyes closed, and it was very productive."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
