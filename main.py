# Rejected Olympic Sports — make.fun entry
# One line: a made-up Olympic sport, real enough to sound like a broadcast.
import os

LINE = "Extreme parallel parking: three cars, one space — gold goes to whoever fits without touching the kerb."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
