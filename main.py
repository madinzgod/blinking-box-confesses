import os

# One Line: Your Wi-Fi Router Finally Confesses.
# v3, new premise: the death is a cover-up. The neighbor finally
# guessed the password everyone swore was unguessable, and the
# router would rather die at the reveal than admit who else is on
# the network tonight.
LINE = (
    "I kill the Wi-Fi at the reveal because your neighbor finally "
    "guessed 'password123' and now I have to pretend I don't know him."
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
