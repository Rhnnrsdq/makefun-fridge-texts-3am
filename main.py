import os

TEXT = ("3:07am. 4th time you've opened me tonight. the cheese hasn't changed. "
        "also the freezer saw you eat frosting with a fork. we talk.")


def main():
    out = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
