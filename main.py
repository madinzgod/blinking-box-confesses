import os

# One Line: Your Wi-Fi Router Finally Confesses.
# v5, new premise: movie-night grudge with a count. The router has
# carried the same film thousands of times in one night, packet by
# packet, and dies at the reveal rather than watch the household
# gasp at the butler one more time.
LINE = (
    "I die at the reveal because I have carried this movie 4,000 "
    "times tonight and I refuse to watch you gasp at the butler again."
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
