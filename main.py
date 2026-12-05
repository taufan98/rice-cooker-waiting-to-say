#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the chosen one-liner to /output/entry.txt (or $OUTPUT_PATH).
Deterministic: no network, no randomness, no time dependence.
"""
import os
import sys

ENTRY = "You keep lifting my lid to check if I'm done, like I'm hiding the rice from you. After eight years, I've decided: yes. Yes, I am."

# Candidates considered (all within the 1-140 char gate):
# 1. (chosen) "You keep lifting my lid to check if I'm done, like I'm hiding
#    the rice from you. After eight years, I've decided: yes. Yes, I am."
#    129 chars. Best on the judge brief: machine's own voice, one specific
#    nightly detail (lid-lifting), twist saved for the last three words.
# 2. "I've steamed ten thousand bowls for you and never once complained -
#    but the day you cooked instant noodles in me, something inside me died."
#    139 chars. Good detail, but the twist lands mid-line, not at the end.
# 3. "You call me old, you eye the new models, but when the power goes out,
#    who do you hug first? That's right. The warm one." 119 chars.
#    Funny, but the twist is a wink, not an ambush.
# 4. "I have watched you burn the toast, flood the sink, and blame the stove.
#    Me? I have never once burned the rice. You're welcome." 126 chars.
#    Strong voice, but lists three details instead of one sharp one.
# 5. "Every night you leave my lid open like I'm a decoration. Tonight I
#    speak: I am not a bowl. I am the reason dinner happened." 123 chars.
#    Announces the joke ("Tonight I speak") instead of ambushing with it.

def main() -> int:
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        print("entry fails the 1-140 character gate", file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
