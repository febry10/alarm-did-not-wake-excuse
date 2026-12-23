#!/usr/bin/env python3
"""make.fun entry: The Funniest One-Line Excuse Your Alarm Clock Gave
for Not Waking You.

Writes ONE funny line (at most 160 characters), in the alarm clock's
own voice, to /output/entry.txt (or $ENTRY_OUTPUT when set, so local
tests can point at a private directory).
"""

import os
import sys


# The entry: first-person alarm-clock voice, concrete detail, the
# punchline lands in the second half. Drafted from 12 candidates and
# mock-judged against the judge's own brief (funny on first read,
# sharp twist, concrete detail, guilty alarm clock that hit snooze
# on itself, quotable, original).
# Candidate lines drafted and mock-judged pairwise against the judge
# brief (funny on first read, sharp twist, concrete detail, guilty
# alarm-clock voice, quotable, original). The winner beat:
#  - "I rang at 6:00 sharp, but your phone was face-down on my snooze
#    button, so technically I filed a complaint and then fell asleep
#    on the job." (funny, but the complaint joke lands soft)
#  - "I did ring -- right into your pillow, which muffled me, smothered
#    me, and frankly did a better job of sleeping than either of us."
#    (good voice, weak twist)
#  - "I was all set to wake you, then I saw your calendar said
#    'dentist' and decided some mercy was in order." (cute, no escalation)
#  - "My battery died at 5:58, two minutes before glory -- I spent my
#    last volt dreaming of the snooze button I never got to press."
#    (poetic, not funny enough on first read)
#  - "I rang, you groaned, the cat sat on me, and honestly the cat had
#    a better argument than your 7 a.m. meeting." (strong, but the cat
#    steals the alarm clock's own guilt)
#  - "I tried to wake you, but your dream was so loud I assumed you
#    were already up and arguing with someone." (clever, thin detail)
#  - "Sorry -- I got distracted watching you sleep-talk your way through
#    a meeting that hadn't happened yet, and I lost track of time."
#    (wordy, twist arrives late)
#  - "I set myself for 6, then remembered you stayed up till 3 watching
#    'one more episode,' and I unionised with your bed." (good twist,
#    'unionised' is abstract for a first read)
#  - "I was ready at 6, but you whispered 'five more minutes' in your
#    sleep and I am legally bound to obey a sleeping boss." (solid,
#    less quotable than the winner)
#  - "My alarm went off, your hand found me first, and I have been
#    face-down in the mattress ever since, screaming into the springs."
#    (vivid, but the punchline is the image, not a twist)
#  - "I rang at six, you hit snooze, I rang at six-nine, you unplugged
#    me -- somewhere in there my job turned into a hostage situation."
#    (same joke as the winner, clunkier rhythm)
# Winner: escalating three-beat confession (rang / snoozed / unplugged)
# with the punchline reframing the job itself as a hostage situation --
# the guiltiest voice, the sharpest twist, the most quotable last line.
LINE = (
    "I rang, you snoozed me, I rang again, you unplugged me \u2014 "
    "at some point this stopped being my job and became a "
    "hostage situation."
)


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > 160:
        print(f"error: entry is {len(text)} chars, over the 160 limit",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
