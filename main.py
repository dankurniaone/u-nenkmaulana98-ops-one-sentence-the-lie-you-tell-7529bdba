import os

TEXT = (
    "Every morning I tell myself I'll reply to everyone today, "
    "then leave my sister Lena's 'are you alive?' unread while "
    "I carefully water the plant she gave me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
