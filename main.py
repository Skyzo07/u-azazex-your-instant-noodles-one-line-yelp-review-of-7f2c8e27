import os

LINE = "★☆☆☆☆ He whispered 'last one' to my brother on Tuesday. It's Friday, 2am, he's crying into my broth because his ex viewed his story — I'm soup, not therapy with MSG."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
