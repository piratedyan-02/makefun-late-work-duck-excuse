#!/usr/bin/env python3
"""Entry for make.fun bounty "One Line: The Funniest Excuse for Being Late to Work" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = "Sorry I'm late — my bus stopped for a duck family, then the driver got out to applaud them across, and honestly, we all had to."
def main():
    assert 1 <= len(TEXT) <= 160
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
