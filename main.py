import os

LINE = (
    "Every morning I tell myself the jeans on the chair are clean enough, "
    "then I sniff the waistband, fail my own test, and sit beside Priya "
    "pretending I passed."
)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
