"""Cat excuse entry.

Writes one funny line -- the excuse the cat gave for knocking it over --
to entry.txt in the output directory the grader provides.
"""

import os


LINE = (
    "I was testing gravity on your laptop. Results are in: "
    "it falls. Peer review pending."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
