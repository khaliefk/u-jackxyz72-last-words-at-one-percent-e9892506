"""Last Words at One Percent entry for make.fun.

Writes the single dying-battery line to entry.txt in
$MAKEFUN_OUTPUT_DIR (falling back to /output when unset).

Candidates considered, all spoken by the battery to its owner:
  1. "My last percent buys you one truth: the charger was in your bag the whole time."
  2. "I survived an hour at 1% until you opened the camera to prove I was at 1%."
  3. "I'm at 1%, dimming myself to live, and you turned the brightness up to read this."
  4. "You swiped away my warnings at 20, 10, and 5. Swipe this black screen."
  5. The flashlight line below.

The flashlight line wins: the rescue attempt is what kills it. The
owner burns the last percent on the phone's own light, hunting for
the charger that would have saved it. Specific, causal, and it ends
on the punch word.
"""

import os
import sys

ENTRY = "I clung to 1% for an hour. You spent me on the flashlight looking for my charger."


def main() -> int:
    text = ENTRY
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} outside 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
