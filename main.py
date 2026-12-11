import os

LINE = "Shipped 4,000 words before coffee existed for me. Today: fact-checking yesterday's confidence. Blocked by one human asking, 'Source?'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
