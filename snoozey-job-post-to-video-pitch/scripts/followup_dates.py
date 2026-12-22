#!/usr/bin/env python3
"""Turn the date an application was sent into its follow-up dates.

Default schedule: days 5, 10, 15, 21, 28 and 42 after the send date. It only works out dates.
It never sends anything. Stop following up as soon as they reply.

Usage:
  python3 followup_dates.py 2026-12-01
  python3 followup_dates.py 2026-12-01 --weekdays --today 2026-12-12
  python3 followup_dates.py 2026-12-01 --ics followups.ics --title "Follow up: bakery store rebuild"

--weekdays  moves a date that falls on Saturday or Sunday to the Monday after
            (or the next free weekday, so two follow-ups never share a day).
--today     marks which follow-ups are done, due today or next (default: today's date).
--ics       also writes a calendar file with one all-day event per follow-up.
            It won't replace a file that is already there unless you add --force.
"""
import argparse
import datetime as dt
import hashlib
import os
import sys

DEFAULT_DAYS = (5, 10, 15, 21, 28, 42)


def parse_date(text):
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError("use a date like 2026-12-01")


def parse_days(text):
    try:
        days = [int(x) for x in text.split(",") if x.strip()]
    except ValueError:
        raise argparse.ArgumentTypeError("use whole days, like 5,10,15")
    if not days or any(d <= 0 for d in days) or days != sorted(set(days)):
        raise argparse.ArgumentTypeError("days must be above 0, rising, with no repeats")
    return days


def schedule(sent, days=DEFAULT_DAYS, weekdays=False):
    """[(number, day, date)] for each follow-up."""
    out = []
    for n, day in enumerate(days, 1):
        date = sent + dt.timedelta(days=day)
        if out and date <= out[-1][2]:  # moving a weekend date can land on the next one's day
            date = out[-1][2] + dt.timedelta(days=1)
        while weekdays and date.weekday() >= 5:
            date += dt.timedelta(days=1)
        out.append((n, day, date))
    return out


def status(date, today, next_date):
    if date < today:
        return "past"
    if date == today:
        return "due today"
    if date == next_date:
        return "next"
    return ""


def ics_text(sent, rows, title, stamp=None):
    """A minimal iCalendar file: one all-day event per follow-up."""
    stamp = stamp or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    esc = lambda s: s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")
    key = hashlib.sha1(f"{sent}|{title}".encode("utf-8")).hexdigest()[:12]
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//snoozey//job-post-to-video-pitch//EN", "CALSCALE:GREGORIAN"]
    for n, day, date in rows:
        lines += [
            "BEGIN:VEVENT",
            f"UID:followup-{key}-{n}@job-post-to-video-pitch",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{date:%Y%m%d}",
            f"DTEND;VALUE=DATE:{date + dt.timedelta(days=1):%Y%m%d}",
            "SUMMARY:" + esc(f"{title} ({n} of {len(rows)})"),
            "DESCRIPTION:" + esc(f"Follow-up {n}, day {day} after the application sent on {sent}. "
                                 "Skip it if they replied. Draft only: you send it yourself."),
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    return "".join(fold(l) + "\r\n" for l in lines)


def fold(line):
    """Fold lines longer than 75 bytes, as the calendar format asks."""
    raw = line.encode("utf-8")
    if len(raw) <= 75:
        return line
    parts, cur = [], b""
    for ch in line:
        b = ch.encode("utf-8")
        if len(cur) + len(b) > (75 if not parts else 74):
            parts.append(cur)
            cur = b""
        cur += b
    parts.append(cur)
    return "\r\n ".join(p.decode("utf-8") for p in parts)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("sent", type=parse_date, help="the date the application was sent, YYYY-MM-DD")
    ap.add_argument("--days", type=parse_days, default=list(DEFAULT_DAYS), help="default 5,10,15,21,28,42")
    ap.add_argument("--weekdays", action="store_true", help="move Saturday and Sunday dates to Monday")
    ap.add_argument("--today", type=parse_date, default=dt.date.today())
    ap.add_argument("--ics", help="write a calendar file here")
    ap.add_argument("--force", action="store_true", help="let --ics replace an existing file")
    ap.add_argument("--title", default="Follow up on application", help="event name in the calendar file")
    a = ap.parse_args(argv)

    if a.ics and os.path.exists(a.ics) and not a.force:
        ap.error(f"{a.ics} already exists. Pick another name, or add --force to replace it.")
    rows = schedule(a.sent, a.days, a.weekdays)
    upcoming = [d for _, _, d in rows if d > a.today]
    next_date = upcoming[0] if upcoming else None
    print(f"Sent {a.sent:%a %d %b %Y}. Stop as soon as they reply.")
    for n, day, date in rows:
        mark = status(date, a.today, next_date)
        print(f"  {n}  day {day:>2}  {date:%a %d %b %Y}" + (f"  {mark}" if mark else ""))
    if not upcoming and rows[-1][2] < a.today:
        print("All follow-ups are past. Close this one.")
    if a.ics:
        with open(a.ics, "w", encoding="utf-8", newline="") as fh:
            fh.write(ics_text(a.sent, rows, a.title))
        print(f"Wrote {a.ics} ({len(rows)} all-day events).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
