import os

LINE = "How kind of you to pass by; my roots have kept a chair empty for the water since spring."


def main():
    os.makedirs("/output", exist_ok=True)
    text = LINE.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
