---
name: snoozey-job-post-to-video-pitch
description: Turn a freelance job post into a two-minute screen-recorded video pitch (spoken lines beside screen cues) plus the short application message that carries the video link. Use when someone pastes a job listing from a freelance site, LinkedIn or a client email and says "write my Loom", "video pitch", "application video", "what do I say in the video", "script for this job" or "write the application".
---

# Job Post to Video Pitch

A video application wins because the buyer sees real work while hearing a real person. This skill writes the words for that video, screen by screen, and the short message that goes with it. It never invents experience.

## What you need

1. **The job post**, pasted in full. Include the screening questions and any "start your reply with..." instructions.
2. **A proof file**: the applicant's real work. Look for `proof.md` in the working folder. If there is none, copy `references/proof-template.md` there, ask the user to fill it in, and stop. Each entry has the project, what the customer can do on it, what the applicant personally did, a link to show on screen, and a result only if it is real and checkable.
3. **Optional:** a few lines of how the applicant actually talks (an old transcript is best), and their speaking pace in words per minute. Default pace is 150.

## Step 1: Read the listing

Write these down before any script line:

- **The need, in plain words.** Paraphrase it. Never repeat their sentence back to them; buyers notice.
- **The kind of work**: website, store, SEO, automation, design, existing-product fix, or other. This picks the proof.
- **Questions asked**, split into two lists: ones that need the video (approach, experience, how you'd do it) and ones text answers just as well (rate, links, availability, hours, references, internet speed).
- **Application rules**: a keyword to start with, a required format, a length limit, a test task.
- **Red flags** worth a note to the user only: unpaid tests, hours far over what they said they can give, budget far below their floor.

## Step 2: Pick the proof

- Pick **one proof line** for the opening: the result from the proof file that best matches the kind of work. If none fits, use the applicant's strongest general result. If there are no checkable results, use what a customer can do on their best live project.
- Pick **two or three projects** to show, best match first. When the listing names a platform (WordPress, Shopify, Webflow, n8n), lead with projects on that platform.
- Private work (client dashboards, automations under NDA) is shown as a drawn flowchart and said that way: "I can't show this live because it's private to a client, so I've drawn it out."

## Step 3: Write the script

Spoken lines go beside screen cues in square brackets. Plain, spoken words: contractions, short sentences, no buzzwords. Use the beats in this order:

1. **[Their listing]** Hi, name, what they do in one line, and that they came across this listing. One confident line ("this is what I do all day").
2. **The need and the proof.** "So it looks like you're looking for [paraphrased need]." Then the proof line: "I actually have a client, [type of business, no name unless allowed], that [result]."
3. **The turn.** "Now I know that's all talk, so let me show you."
4. **[Their own site or portfolio]** Ten seconds. What it is, one thing worth noticing.
5. **[Their site, only with a real finding]** One or two sentences on something actually seen on the buyer's site, and what to do about it. Skip this beat when there is no real finding.
6. **[Project tabs]** Per project: who the business is, what their customers can do on the site, what the applicant did, the result if real. When the proof line already named this project, open with "this is the one I mentioned earlier" instead of repeating the result.
7. **[Their listing]** Answer only the video questions, one line each: "Now you asked about...", "You also asked about...". Everything else goes in the message, with no "it's in my message" line for each.
8. **The close.** A rough timeline if it fits, an invite to a short call to scope what they actually need, a friendly sign-off.

Timing for a two-minute pitch: about 15 seconds on beats 1 to 3, 75 on the work, 20 on answers, 10 on the close. Cut biography before you cut proof.

## Step 4: Check the timing

Save the script as `pitch.md` and run:

```bash
python3 <skill>/scripts/pitch_timer.py pitch.md --wpm 150 --target 120
```

It prints seconds per screen cue and the total, and flags any cue over 40 seconds. Trim until it passes. If the applicant gave a real recording of themselves, use its pace.

## Step 5: Write the message

- The video link first, as `[video link]` until the user has it.
- Follow every application rule from step 1 (start keyword, format, length).
- Answer the text-only questions in one or two lines each.
- Price: only if the user has a written pricing rule. Otherwise, "I'll give you a real figure once I've scoped out what you actually need."
- No sign-off block with phone numbers or email unless the platform allows and the user asks.
- Under 150 words unless the listing asks for more.

## Rules

- Every claim comes from the proof file or the listing. A missing fact is a note to the user, outside the copy, never a guess.
- No client names unless the proof file says they may be named.
- No "I hope this message finds you well", no "I'm passionate about", no em dashes.
- Read the finished script aloud once, or ask the user to. Anything they trip on gets rewritten.

## Output

1. A short read of the listing (need, kind, questions split, rules, red flags).
2. The script with screen cues.
3. The timer result.
4. The message.
5. A list of tabs to open before recording, in order.

`references/example.md` shows a full run on a made-up listing.
