"""Your Job in 2027: The Sharpest Line -- v2 entry.

Writes one line (1-140 chars, one sentence) about what AI does to a
truck driver's job by 2027 to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, deterministic, no network, no writes beside itself.
"""

import os

LINE = "By 2027, AI will drive every truck — and the driver's job will be backing the trailer into a dock the robot won't touch."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
