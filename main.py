import os

LINE = "In 2027, a sovereign wealth fund will buy Bitcoin openly, and the price will fall, because everyone will realize the exit just got smaller."


def pick_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main():
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as verify:
        written = verify.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the intended line")
    if not 1 <= len(written) <= 200 or not written.strip():
        raise SystemExit("entry.txt falls outside the 1-200 character gate")


if __name__ == "__main__":
    main()
