import os

LINE = "I tapped it twice, looked you in the eye, then evicted it from my sunbeam \u2014 it never paid rent."

def main():
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
