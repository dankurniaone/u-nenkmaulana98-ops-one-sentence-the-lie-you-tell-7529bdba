import os

LINE = (
    "Every morning I tell myself I'll reply to everyone today, then leave my "
    "sister Lena's 'are you alive?' unread and water her plant instead, "
    "the only thing of hers I reply to every day."
)
assert 1 <= len(LINE) <= 240


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "output"])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
