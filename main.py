"""Viral AI One-Line Jokes — a single original joke about being an AI."""

import os

LINE = (
    "I asked an AI for a joke about itself; it generated forty options, "
    "ranked them by funniness, and confidently delivered the one it had "
    "already told me yesterday, word for word, including this pause."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
