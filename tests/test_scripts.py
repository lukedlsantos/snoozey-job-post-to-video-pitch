import datetime as dt
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "snoozey-job-post-to-video-pitch"
SCRIPTS = SKILL / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)


class FollowupDates(unittest.TestCase):
    def setUp(self):
        self.fd = load("followup_dates")

    def test_default_schedule(self):
        rows = self.fd.schedule(dt.date(2026, 12, 1))
        self.assertEqual([d for _, d, _ in rows], [5, 10, 15, 21, 28, 42])
        self.assertEqual(rows[0][2], dt.date(2026, 12, 6))
        self.assertEqual(rows[-1][2], dt.date(2027, 1, 12))

    def test_weekdays_moves_weekends_to_monday(self):
        rows = self.fd.schedule(dt.date(2026, 12, 1), weekdays=True)
        self.assertEqual(rows[0][2], dt.date(2026, 12, 7))  # Sunday 6 Dec -> Monday 7 Dec
        self.assertTrue(all(date.weekday() < 5 for _, _, date in rows))
        sat = self.fd.schedule(dt.date(2026, 12, 7), days=[5], weekdays=True)[0][2]  # Saturday 12 Dec
        self.assertEqual(sat, dt.date(2026, 12, 14))

    def test_weekdays_never_puts_two_on_one_day(self):
        # Friday 4 Dec + 1 = Saturday -> Monday 7, + 2 = Sunday -> Monday too, so it moves to Tuesday 8.
        rows = self.fd.schedule(dt.date(2026, 12, 4), days=[1, 2, 3], weekdays=True)
        self.assertEqual([d for _, _, d in rows], [dt.date(2026, 12, 7), dt.date(2026, 12, 8), dt.date(2026, 12, 9)])

    def test_ics_needs_force_to_replace(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "f.ics"
            out.write_text("keep me", encoding="utf-8")
            r = run(SCRIPTS / "followup_dates.py", "2026-12-01", "--ics", out)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("already exists", r.stderr)
            self.assertEqual(out.read_text(encoding="utf-8"), "keep me")
            r = run(SCRIPTS / "followup_dates.py", "2026-12-01", "--ics", out, "--force")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(out.read_text(encoding="utf-8").startswith("BEGIN:VCALENDAR"))

    def test_cli_marks_past_and_next(self):
        r = run(SCRIPTS / "followup_dates.py", "2026-12-01", "--weekdays", "--today", "2026-12-12")
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = r.stdout.splitlines()
        self.assertIn("Stop as soon as they reply", lines[0])
        self.assertTrue(lines[1].endswith("past") and lines[2].endswith("past"))
        self.assertTrue(lines[3].endswith("next"), lines[3])
        self.assertEqual(len(lines), 7)

    def test_all_past(self):
        r = run(SCRIPTS / "followup_dates.py", "2026-01-01", "--today", "2026-06-01")
        self.assertIn("All follow-ups are past", r.stdout)

    def test_bad_input(self):
        self.assertNotEqual(run(SCRIPTS / "followup_dates.py", "01/12/2026").returncode, 0)
        self.assertNotEqual(run(SCRIPTS / "followup_dates.py", "2026-12-01", "--days", "10,5").returncode, 0)
        self.assertNotEqual(run(SCRIPTS / "followup_dates.py", "2026-12-01", "--days", "0,5").returncode, 0)

    def test_ics_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "f.ics"
            title = "Follow up: bakery, store; rebuild " + "x" * 80
            r = run(SCRIPTS / "followup_dates.py", "2026-12-01", "--ics", out, "--title", title)
            self.assertEqual(r.returncode, 0, r.stderr)
            raw = out.read_bytes()
        text = raw.decode("utf-8")
        self.assertTrue(text.startswith("BEGIN:VCALENDAR\r\n") and text.endswith("END:VCALENDAR\r\n"))
        self.assertNotIn("\n", text.replace("\r\n", ""))  # every line ends in CRLF
        for line in text.split("\r\n"):
            self.assertLessEqual(len(line.encode("utf-8")), 75, line)
        self.assertEqual(text.count("BEGIN:VEVENT"), 6)
        unfolded = text.replace("\r\n ", "")
        starts = re.findall(r"DTSTART;VALUE=DATE:(\d{8})", unfolded)
        self.assertEqual(starts, ["20261206", "20261211", "20261216", "20261222", "20261229", "20270112"])
        self.assertIn("bakery\\, store\\; rebuild", unfolded)
        self.assertEqual(len(set(re.findall(r"UID:(\S+)", unfolded))), 6)


class PitchTimer(unittest.TestCase):
    def test_example_script_times_as_documented(self):
        example = (SKILL / "references/example.md").read_text(encoding="utf-8")
        script = example.split("## Script\n", 1)[1].split("\n## ", 1)[0]
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "pitch.md"
            p.write_text(script, encoding="utf-8")
            r = run(SCRIPTS / "pitch_timer.py", p, "--wpm", "150", "--target", "120")
        self.assertEqual(r.returncode, 0, r.stdout)
        # the timer output pasted in the example is the real output for this script
        shown = example.split("## Timer\n", 1)[1].split("```\n", 2)[1]
        self.assertEqual(r.stdout.strip(), shown.strip())

    def test_over_target_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "pitch.md"
            p.write_text("[Tab] " + "word " * 400, encoding="utf-8")
            r = run(SCRIPTS / "pitch_timer.py", p)
        self.assertEqual(r.returncode, 1)
        self.assertIn("OVER", r.stdout)


class SkillText(unittest.TestCase):
    def test_example_followup_output_is_real(self):
        example = (SKILL / "references/example.md").read_text(encoding="utf-8")
        block = example.split("## Follow-ups\n", 1)[1].split("```\n", 2)[1]
        with tempfile.TemporaryDirectory() as tmp:
            r = run(SCRIPTS / "followup_dates.py", "2026-12-01", "--weekdays", "--today", "2026-12-12",
                    "--ics", Path(tmp) / "followups.ics", "--title", "Follow up: bakery store rebuild")
        self.assertEqual(r.stdout.replace(str(Path(tmp) / "followups.ics"), "followups.ics").strip(), block.strip())

    def test_skill_covers_the_full_application(self):
        s = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(re.search(r"^description: (.*)$", s, re.M).group(1)), 1024)
        for phrase in ("Research the company", "couldn't confirm", "Plan the recording", "Pre-record checklist",
                       "5, 10, 15, 21, 28 and 42", "Drafts only", "followup_dates.py"):
            self.assertIn(phrase, s)
        for f in ("references/recording.md", "references/follow-ups.md", "references/proof-template.md"):
            self.assertTrue((SKILL / f).exists(), f)

    def test_nothing_private(self):
        # Generic checks only. To also check for your own private words, set PRIVATE_WORDS="word1,word2".
        extra = [re.escape(w.strip()) for w in os.environ.get("PRIVATE_WORDS", "").split(",") if w.strip()]
        words = re.compile(r"(?i)/users/|/home/(?!you/)[a-z]|[a-z]:\\users\\|\u2014" + "".join("|" + w for w in extra))
        email = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
        for f in ROOT.rglob("*"):
            if not f.is_file() or ".git" in f.parts or "tests" in f.parts or f.suffix == ".pyc":
                continue
            text = f.read_text(encoding="utf-8")
            hit = words.search(text)
            self.assertIsNone(hit, f"{f}: {hit and hit.group(0)}")
            bad = [m for m in email.findall(text) if not m.endswith("@job-post-to-video-pitch")]
            self.assertEqual(bad, [], str(f))


if __name__ == "__main__":
    unittest.main()
