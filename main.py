import os

TEXT = (
    "Just one more dependency: it only adds 4,000 transitive packages "
    "to tell me if a number is odd, and now removing anything feels like "
    "pulling a Jenga block from production at 3 a.m."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
