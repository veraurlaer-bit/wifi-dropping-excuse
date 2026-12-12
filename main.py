"""Write this router's one-line excuse for dropping the connection."""

import os

LINE = (
    "In my defense, I was carrying 41 devices and a microwave's gossip "
    "on two blinking lights — one of us was going to faint, and it "
    "wasn't going to be the microwave."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
