"""Write the one-line confession to /output/entry.txt."""

import os

LINE = (
    "'Play hard to get,' my sister said, so I left my crush on read "
    "for a month; she's now engaged to the guy who texted back."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
