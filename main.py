import os

# "We're like a family here" — translated into what it actually promises.
# The line is built from the three beats of the translation, in order:
#   1. the big group chat, where the family performs being a family
#      and everyone is lovely;
#   2. the smaller group chat, where the family is actually a family
#      and everyone is honest;
#   3. the day a message lands in the wrong chat — and the whole
#      family goes silent at once.
PARTS = (
    "We're like a family here: one big group chat where everyone's lovely, ",
    "a smaller one where everyone's honest, ",
    "and total silence the day someone posts in the wrong one.",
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
