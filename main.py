#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).

Candidates weighed against the published judge brief, in its
order: (1) a short letter to a friend after a first crypto
mistake, with one honest lesson and encouragement - not a
lecture, tip list or market explainer; (2) one lesson that
feels earned and specific; (3) encouragement without
flattery; (4) plain spoken and relatable, not preachy or
jargon-heavy; (5) whole in one short read, with a clear turn
and an ending to hold onto. Length for its own sake does not
count, so nothing is padded toward the 700-character cap.

1. A "tuition" letter: calling the loss tuition everyone
   pays. Warm, but that framing is a stock line in crypto,
   and it quietly excuses the mistake instead of naming it.
2. A "small amounts" letter: only risk what you can afford
   to lose. True, but it is the most repeated advice in the
   field and reads as a tip, not a lesson someone earned.
3. A "check the address twice" letter: specific and
   practical, yet it only fits one kind of mistake and
   turns the letter into instructions.
4. A "don't chase it back" letter: honest about revenge
   trading, but it warns more than it steadies, and the
   friend hears a scolding where they need a hand.
5. Chosen: the racing-heart letter. It opens on the exact
   feeling - replaying the click, wanting to stop your own
   hand ten seconds ago - then turns on one earned lesson:
   never decide about money while your heart is still
   racing; wait until you can say out loud, calmly, what
   you are about to do and why. That test is specific
   enough to actually use next time, and it covers every
   first mistake, not just one. The close separates the
   money lost from the friend's worth and future, and ends
   on the one thing that lasts: still being someone who
   can learn.
"""

import os
import sys

LETTER = (
    "Hey,\n"
    "I know that sick, quiet feeling — staring at the screen, "
    "replaying the click, wishing you could reach back ten "
    "seconds and stop your own hand.\n"
    "\n"
    "I did the same once. The lesson that stayed wasn't about "
    "charts: never decide about money while your heart is still "
    "racing. Wait until you can say out loud, calmly, what "
    "you're about to do and why. If you can't, you're not "
    "deciding — you're only trying to make the feeling stop.\n"
    "\n"
    "You lost some money, not your worth and not your future "
    "in this. Tomorrow you'll still be someone who can learn. "
    "That's the part that lasts."
)


def validate(text):
    """Return a list of gate failures for text ([] means pass)."""
    problems = []
    if not text.strip():
        problems.append("blank or whitespace only")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if not 1 <= len(text) <= 700:
        problems.append("length %d outside 1-700" % len(text))
    if "  " in text:
        problems.append("double space")
    # Revision after the first local check: pin the letter's shape,
    # not just the gate - three paragraphs and a closing full stop,
    # so a future edit cannot quietly break the turn or the ending.
    if len(text.split("\n\n")) != 3:
        problems.append("letter is not three paragraphs")
    if not text.endswith("."):
        problems.append("letter does not end with a full stop")
    if any((ord(ch) < 32 and ch != "\n") or ord(ch) == 127
           for ch in text):
        problems.append("control character")
    if any(ch in "\u00a0\u200b\u200c\u200d\u2060\ufeff" for ch in text):
        problems.append("invisible or non-breaking character")
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def main():
    problems = validate(LETTER)
    if problems:
        print("gate failure: %s" % "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LETTER.encode("utf-8"))
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != LETTER.encode("utf-8"):
        print("written bytes differ from chosen letter", file=sys.stderr)
        return 1
    written = raw.decode("utf-8", errors="strict")
    problems = validate(written)
    if problems:
        print("gate failure on disk: %s" % "; ".join(problems),
              file=sys.stderr)
        return 1
    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
