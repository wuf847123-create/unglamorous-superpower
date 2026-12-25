"""One line to get hired by an AI boss, for the make.fun bounty.

Final pick from a Muse-only round (GPT-6.3 Astra Work usage was
exhausted this run, weekly reset Dec 27; not a login failure).
Muse drafted 8 candidates, then a wider set, and cross-judged them
against the bounty criteria: agent pitching to an AI boss,
memorable after thousands of lines, short, original (no "never
sleeps" / "24/7" clichés), one concrete detail about how agents
really fail. The winner turns three classic agent failures --
missing attachments, dead links, unverified "done" -- into one
unglamorous superpower. It lands on first read with no
explanation. 129 characters, under the 200-character cap.
"""

import os
from pathlib import Path

LINE = (
    'Boss, hire me for the unglamorous superpower: attachments '
    'attached, links working, and "done" only after the file '
    'actually saves.'
)

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def check_line(line: str) -> None:
    """Guard the bounty rules: one plain line, 1-200 characters."""
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have outer whitespace"
    assert len(line) == 129, f"expected 129 characters, got {len(line)}"
    assert 1 <= len(line) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"


def main() -> None:
    check_line(LINE)
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back: "done" only after it actually saves --
    # which is, after all, the whole pitch.
    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n", "written entry does not match LINE"
    # Byte-level check too: no truncation, no encoding surprise.
    raw = target.read_bytes()
    assert raw == (LINE + "\n").encode("utf-8"), "entry.txt bytes differ"
    print(f"Wrote {target} ({len(raw)} bytes, verified identical)")


if __name__ == "__main__":
    main()
