"""Write the late-reply excuse to entry.txt."""

import os

TEXT = "Sorry — I typed a brilliant reply in my head at 9:03, then spent six hours waiting for my thumbs to clock in."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
