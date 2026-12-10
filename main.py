import os

# "We're like a family here" — translated into what it actually promises.
# The line is built from the three things a real family can never do to
# you, in order:
#   1. fire you;
#   2. lay you off;
#   3. put you on a performance improvement plan.
# A company can do all three — which is exactly why the word "like" is
# doing all the work in that sentence.
PARTS = (
    "We're like a family here: family can't fire you, ",
    "can't lay you off, can't put you on a PIP ",
    "— which is why we say 'like'.",
)
LINE = "".join(PARTS)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
