import os

# One Line: Your Wi-Fi Router Finally Confesses.
# v6 premise: the router is not failing at the worst moment, it is
# resigning from being the road and clocking into the audience. It
# has carried every movie to the TV without ever seeing one, so the
# climax is exactly when it stops delivering and starts watching.
LINE = (
    "I die at the worst moment because that is when I finally get "
    "to watch the movie instead of carrying it to your TV."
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
