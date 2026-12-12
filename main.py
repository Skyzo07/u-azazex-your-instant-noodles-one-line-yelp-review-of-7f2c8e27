"""One-line Yelp review, written by the instant noodles themselves.

The joke is the witness: the packet heard the promise on Tuesday, sat
through the Friday 2am breakdown, and reviews the life choices it was
forced to watch from inside the broth. One star, because soup should
never have to do emotional labor.
"""

from pathlib import Path

LINE = "★☆☆☆☆ He whispered 'last one' to my brother on Tuesday. It's Friday, 2am, he's crying into my broth because his ex viewed his story — I'm soup, not therapy with MSG."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
