import os

TEXT = (
    "Ho ho—oops! The elves sorted by vibes this year, so your bike "
    "went to a goldfish who now refuses to swim."
)


def main():
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry text out of bounds")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
