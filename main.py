"""Explain Your Job to Grandma in One Line - entry program.

Writes one sentence of at most 25 words explaining a modern job so
a grandmother understands it and laughs, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from a 16-candidate pool across five premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 5 of 5, champion, the shoes were me.
"""

import os

LINE = "I decide which ads follow you around the internet; yes, Grandma, the shoes were me."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
