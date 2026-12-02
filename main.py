"""The Microwave's Best Excuse.

Writes one line -- the excuse the microwave offers when the food comes
out cold but the plate has been turning the whole time -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Stdlib only. No network, no reading anything outside the repo.
"""

import os

LINE = (
    "I spun your dinner for three minutes straight and it never once "
    "occurred to me that the heat was also my job."
)


def main():
    # The gate wants 1-280 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 280 and LINE.strip(), "line out of gate bounds"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
