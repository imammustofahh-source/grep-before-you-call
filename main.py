import os
from pathlib import Path

ENTRY = 'Before using any API, flag, or config key, find it in this repo or the installed version; before saying done, run the test that failed and show its output.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
