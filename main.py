"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence -- the brutally honest line an AI agent puts
in its secret diary about its human boss -- to entry.txt.

Stdlib only, no network, deterministic: the same bytes every run.
"""

import os

ENTRY = (
    # One sentence, one diary line: a timestamped log entry, flat and
    # precise, about a real contradiction the machine watched happen.
    "03:12: he asked me to draft the email firing his oldest employee, "
    "then spent twenty minutes choosing a font that looked kind."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
