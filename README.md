# Snoozey Job Post to Video Pitch

**Paste a job post. Get the two-minute video that wins it, and everything around it.**

A free Claude Code skill from [snoozey](https://snoozeyai.com). It reads a freelance job post, researches the company, picks the right proof from your own work, and writes your video application screen by screen. Then it plans the recording, writes the short message that carries the link, and drafts your follow-ups with their dates.

## What you get

- A quick read of the listing: what they really need, which questions need the video and which can go in text, and any rules (like "start your reply with...").
- Company research with a source for every fact, and a list of what it couldn't confirm.
- A script with screen cues: what to say on each tab, in plain spoken words.
- A timer that adds up your seconds per screen and tells you what to cut.
- A recording plan: the tabs to open in order, what's on screen for each part, and a checklist so nothing private shows.
- The application message, video link first, with the text-only answers.
- Six follow-up drafts for days 5, 10, 15, 21, 28 and 42, each one different, stopping at the first reply. A small script works out the dates and can write a calendar file.

It never invents experience or facts. Every claim comes from your own proof file, the listing or a sourced fact.

**Drafts only.** It never sends a message, submits an application or signs in anywhere. You read it and send it yourself.

## Install

Paste this into Claude Code:

```text
Install the Claude Code skill from https://github.com/lukedlsantos/snoozey-job-post-to-video-pitch: clone it, make ~/.claude/skills if it's missing, and copy its snoozey-job-post-to-video-pitch folder into ~/.claude/skills/.
```

Or do it by hand:

```bash
git clone --depth 1 https://github.com/lukedlsantos/snoozey-job-post-to-video-pitch
mkdir -p ~/.claude/skills
cp -r snoozey-job-post-to-video-pitch/snoozey-job-post-to-video-pitch ~/.claude/skills/
```

Needs Python 3 for the two scripts. Nothing else.

## Use

The first time, it gives you a short proof file to fill in: your projects, links and real results. After that:

```text
write my video pitch for this job: [paste the post]
research this company before I record
what do I say in the video for this listing?
time my pitch script
I sent the application on 2026-12-01, when do I follow up?
```

The follow-up dates on their own:

```bash
python3 ~/.claude/skills/snoozey-job-post-to-video-pitch/scripts/followup_dates.py 2026-12-01 --weekdays --ics followups.ics
```

`--weekdays` moves weekend dates to the Monday. `--ics` writes one all-day calendar reminder per follow-up.

See a full run on a made-up listing in [example.md](snoozey-job-post-to-video-pitch/references/example.md).

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

[MIT](LICENSE).
