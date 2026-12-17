import os

# One Line: Your Wi-Fi Router Finally Confesses.
# v4, new premise: smart-home politics. The appliances the router
# carries all day hold their nightly meeting on its own network,
# and the one device that makes the meeting possible keeps getting
# voted off it.
LINE = (
    "Every night I die because the vacuum, the doorbell, and the "
    "fridge hold a meeting on my network and vote me off it."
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
