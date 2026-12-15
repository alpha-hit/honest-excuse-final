#!/usr/bin/env python3
"""The Honest Excuse — final-round entry.

Brief: one line, the excuse a person gives their boss for missing a
deadline. Judged pairwise: funniest first, then most honest, then most
recognisable working week. The honesty itself has to be the twist.

Three original candidates drafted for this round:

1. "Sorry it's late — for three days my status said 'In progress'
   because the dropdown had no option for 'haven't started, but I open
   it and feel guilty daily'; by Thursday, updating that dropdown was
   the only part I'd finished."
   Rejected: recognisable, but the laugh arrives late and the line
   runs long; status-dropdown jokes are a crowded corner.

2. "Honestly, I did everyone else's 'quick favour' first — 11 of
   them, including fixing a printer at 4:40 — because saying no to
   them felt harder than disappointing you, which is a terrible
   ranking system."
   Rejected: too honest in the wrong direction; it reads partly as a
   complaint about colleagues, and the boss is the punchline's victim
   rather than its audience.

3. "Sorry it's late: I read your 47-word brief 19 times since Monday
   hunting for the hidden hard part, found none, so I invented one —
   and that's the part that's late."
   Chosen: concrete numbers (47 words, 19 readings, since Monday), a
   fresh angle (overthinking a simple brief, not procrastination,
   meetings, or the easy 90%), and the twist lands last — the delay
   is self-inflicted scope invention, confessed to the boss's face.
   It also avoids both prior rounds' angles (finished-early/sent-
   strategically; waiting to become a different person).

The program validates the line (single line, length, beat order,
pinned digest), writes it to entry.txt in $MAKEFUN_OUTPUT_DIR (or the
current directory), reads it back, and prints it.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry it's late: I read your 47-word brief 19 times since Monday "
    "hunting for the hidden hard part, found none, so I invented one "
    "\u2014 and that's the part that's late."
)

# Beats must appear in this order: apology, evidence, hunt, confession,
# twist. If a future edit reorders them, the joke dies before it ships.
BEATS = ["Sorry it's late", "47-word brief", "19 times", "hidden hard part",
         "invented one", "that's the part that's late"]

# Pinned so an accidental edit to LINE fails loudly instead of shipping
# a different joke than the one that was judged on paper.
LINE_SHA256 = "cbc91ac58dda539e3c90ba587ba20bc00367752d26cb5a079dbd947c6fd8649c"


def check_line(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 80 <= len(line) <= 240:
        raise ValueError(f"entry length {len(line)} outside 80..240")
    pos = -1
    for beat in BEATS:
        nxt = line.find(beat, pos + 1)
        if nxt < 0:
            raise ValueError(f"missing or out-of-order beat: {beat!r}")
        pos = nxt
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != LINE_SHA256:
        raise ValueError("line no longer matches its pinned digest")
    return line


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        back = fh.read().rstrip("\n")
    if back != line:
        raise RuntimeError("read-back mismatch")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
