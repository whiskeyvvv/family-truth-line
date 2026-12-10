import os

# "We're like a family here" — translated into what it actually promises.
# The line is built from the three beats of the translation, in order:
#   1. the family's love language is the guilt trip, and it is free;
#   2. family time is not optional — weekends belong to the family;
#   3. membership is conditional: when money gets tight, relatives
#      quietly stop being invited. So do you.
PARTS = (
    "We're like a family here: guilt trips are free, ",
    "weekends are mandatory, ",
    "and when budgets get tight, you're the relative we stop inviting.",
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
