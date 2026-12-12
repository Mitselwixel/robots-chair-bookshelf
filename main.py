"""Entry: a robot vacuum apologizes, then rearranges the furniture anyway."""

import os

ENTRY = (
    "My robot vacuum apologized for bumping my chair, then quietly moved "
    "the chair to its preferred spot; I now eat dinner facing the bookshelf."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
