"""Explain Your Job to Grandma in One Line - entry program.

Writes one sentence of at most 25 words explaining a modern job so
a grandmother understands it and laughs, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from a 16-candidate pool across five premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 4 of 5, hospital computers awake.
"""

import os

LINE = "I keep the hospital's computers awake so the doctors can finally get some sleep."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
