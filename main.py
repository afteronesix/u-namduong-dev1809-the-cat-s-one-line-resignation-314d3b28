import os

LINE = (
    "Please accept my resignation: you closed the bathroom door, "
    "abolishing my supervisory post without consultation, notice, "
    "or severance tuna."
)


def main():
    """Write the cat's one-line resignation letter to entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
