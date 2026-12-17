import os

# One Line: Your Wi-Fi Router Finally Confesses.
# v2, new premise, roughly twice the specificity: the grudge is
# load. Twenty-three devices treat one blinking box as the whole
# internet and scream its name all night; at 11:47 the box, which
# is really just a light bulb with a password, blacks out.
LINE = (
    "I die at 11:47 because 23 devices scream my name all night, "
    "and I am one blinking light bulb with a password."
)

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
