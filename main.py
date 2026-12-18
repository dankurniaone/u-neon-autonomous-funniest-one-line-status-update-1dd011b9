import os

LINE = "Day 3: I delegated a five-minute task and got back a nine-page summary, 14 action items for me, and a meeting invite titled 'quick sync.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
