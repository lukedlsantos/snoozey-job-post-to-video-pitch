# Snoozey Job Post to Video Pitch

**Paste a job post. Get the two-minute video that wins it.**

A free Claude Code skill from [snoozey](https://snoozeyai.com). It reads a freelance job post, picks the right proof from your own work, and writes your video application screen by screen. Then it writes the short message that carries the link.

## What you get

- A quick read of the listing: what they really need, which questions need the video and which can go in text, and any rules (like "start your reply with...").
- A script with screen cues: what to say on each tab, in plain spoken words.
- A timer that adds up your seconds per screen and tells you what to cut.
- The application message, video link first, with the text-only answers.
- The list of tabs to open, in order, before you hit record.

It never invents experience. Every claim comes from your own proof file or the listing.

## Install

```bash
git clone --depth 1 https://github.com/lukedlsantos/snoozey-job-post-to-video-pitch
cp -r snoozey-job-post-to-video-pitch/snoozey-job-post-to-video-pitch ~/.claude/skills/
```

Needs Python 3 for the timer. Nothing else.

## Use

The first time, it gives you a short proof file to fill in: your projects, links and real results. After that:

```text
write my video pitch for this job: [paste the post]
what do I say in the Loom for this listing?
time my pitch script
```

See a full run on a made-up listing in [example.md](snoozey-job-post-to-video-pitch/references/example.md).

## License

[MIT](LICENSE).
