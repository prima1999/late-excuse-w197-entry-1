import os

FRAGMENTS = [
    "Sorry I'm late — a goose stood in the road ",
    "like it owned the company, ",
    "and I wasn't about to argue with senior management.",
]


def excuse_line():
    text = "".join(FRAGMENTS)
    return text.strip()


def main():
    line = excuse_line()
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    raise SystemExit(main())
