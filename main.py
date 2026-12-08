"""Write the coding-agent sentence entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Before using any API, flag, or config key, find it in this repo or the "
    "installed version; before saying done, run the test that failed and show its output."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
