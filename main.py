"""make.fun entry: The GPS Has No Idea Where You Are.

The program writes exactly one joke line, spoken in the voice of a GPS
unit to a driver who is completely lost, to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR.
"""

import os


LINE = (
    "In 300 metres, take the third exit. "
    "There are only two exits. I believe in you."
)


def main() -> None:
    # The harness mounts the output dir and hands it over in the
    # environment; only fall back to the default path if it is absent.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
