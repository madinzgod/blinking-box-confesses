import os

# One Line: Your Wi-Fi Router Finally Confesses.
# v6, strongest premise: the router is not dying, it is clocking
# into the audience. It has carried every movie night to the TV
# without ever seeing one, so at the worst moment it stops being
# the road and becomes a viewer.
LINE = (
    "I die at the worst moment because that is when I finally get "
    "to watch the movie instead of carrying it to your TV."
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
