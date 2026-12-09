import os

LINE = "refactor: small cleanup, only 214 files changed (everything is fine)"


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 140 or "\n" in line:
        raise ValueError("entry must be one line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
