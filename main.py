import os

# One Line: Your Wi-Fi Router Finally Confesses.
# v7 premise: peak hour is not traffic, it is a shouting match, and
# the loudest voice belongs to a device that does nothing. Specific
# absurd detail (the printer) carries the deadpan confession, and
# the worst moment is simply when the whole house shouts at once.
LINE = (
    "I die at the worst moment because 14 devices ask me for the "
    "internet at once, and the printer, which has not printed "
    "since 2023, asks the loudest."
)

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE
assert LINE.endswith(".")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
