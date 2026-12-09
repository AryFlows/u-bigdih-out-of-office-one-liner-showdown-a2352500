import os

LINE = (
    "Out until Monday \u2014 I'm losing to my niece at Uno, "
    "winning at naps, and will be back rested, replies and all."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
