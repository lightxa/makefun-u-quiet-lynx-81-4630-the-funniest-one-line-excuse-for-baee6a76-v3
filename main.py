import os

LINE = "I am still in pajamas at dinner because my toddler put my jeans in the toy oven, wiped jam on my clean shirt, then fell asleep on me, and nobody wakes the tiny arsonist."


def main():
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
