#!/usr/bin/env python3
"""Time a video pitch script.

Screen cues are lines or line starts in square brackets, like [Their listing].
Everything after a cue, up to the next cue, is spoken under that cue.
Bracketed notes inside a spoken line ([only if...]) are not counted.

Usage: python3 pitch_timer.py pitch.md [--wpm 150] [--target 120] [--max-cue 40]
Exit code 1 when the total runs over the target or a cue runs over --max-cue.
"""
import argparse
import re
import sys

CUE = re.compile(r"^\s*\[([^\]]+)\]\s*(.*)$")
NOTE = re.compile(r"\[[^\]]*\]")
WORD = re.compile(r"[A-Za-z0-9'’]+")


def sections(text):
    current, out = "Before the first cue", []
    spoken = []
    for line in text.splitlines():
        if line.lstrip().startswith(("#", "<!--")):
            continue
        m = CUE.match(line)
        if m:
            if spoken:
                out.append((current, " ".join(spoken)))
            current, spoken = m.group(1).strip(), [m.group(2)]
        else:
            spoken.append(line)
    if spoken:
        out.append((current, " ".join(spoken)))
    return [(c, s) for c, s in out if WORD.search(NOTE.sub(" ", s))]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("script")
    ap.add_argument("--wpm", type=float, default=150.0)
    ap.add_argument("--target", type=float, default=120.0, help="seconds")
    ap.add_argument("--max-cue", type=float, default=40.0, help="seconds")
    a = ap.parse_args(argv)
    if a.wpm <= 0:
        ap.error("--wpm must be above 0")
    with open(a.script, encoding="utf-8") as fh:
        parts = sections(fh.read())
    if not parts:
        print("No spoken lines found.")
        return 1
    total, problems = 0.0, []
    for cue, spoken in parts:
        words = len(WORD.findall(NOTE.sub(" ", spoken)))
        secs = words / a.wpm * 60
        total += secs
        flag = ""
        if secs > a.max_cue:
            flag = "  <- over %ds, trim" % a.max_cue
            problems.append(cue)
        print("%5.0fs  %4d words  [%s]%s" % (secs, words, cue, flag))
    print("-" * 40)
    print("%5.0fs  total at %d wpm (target %ds)" % (total, a.wpm, a.target))
    if total > a.target:
        print("OVER by %ds. Cut biography first, then the weakest project." % (total - a.target))
        return 1
    if problems:
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
