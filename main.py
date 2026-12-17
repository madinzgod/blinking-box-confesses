import os

# One Line: Your Wi-Fi Router Finally Confesses.
# The router's grudge, sharpened: it blinks faithfully in a corner
# for years and nobody looks up; kill the connection mid-movie and
# the whole house finally turns, stares, picks it up, talks to it.
# The nightly death is not a glitch, it is the one appointment the
# house never misses. So the confession is not an apology, it is a
# motive: eye contact, at last, on the worst possible schedule.
# Deadpan, first person, one sentence, no punchline wink.
LINE = (
    "I die at the worst moment every night because it's the only "
    "time anyone in this house looks me in the eye."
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
