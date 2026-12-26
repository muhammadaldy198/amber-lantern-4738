"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself one egg is enough, then at 7:41 the second yolk "
    "breaks in the pan and I call it fate with toast."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
