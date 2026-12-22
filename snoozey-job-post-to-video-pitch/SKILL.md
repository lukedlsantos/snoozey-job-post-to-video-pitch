---
name: snoozey-job-post-to-video-pitch
description: Turn a freelance job post into a complete application, as drafts: sourced company research, a two-minute screen-recorded video pitch (spoken lines beside screen cues), a recording plan with a pre-record checklist, the short message that carries the video link, and six follow-up drafts with their dates and a calendar file. Never sends or applies. Use when someone pastes a job listing from a freelance site, LinkedIn or a client email and says "write my Loom", "video pitch", "application video", "what do I say in the video", "script for this job", "write the application", "research this company" or "when do I follow up".
---

# Job Post to Video Pitch

A video application wins because the buyer sees real work while hearing a real person. This skill researches the company, writes the words for that video screen by screen, plans the recording, writes the short message that goes with it, and drafts the follow-ups. It never invents experience or facts.

**Drafts only.** It never sends a message, submits an application, books anything or signs in anywhere. The user reads every draft and sends it themselves.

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

## Step 2: Research the company

Do this before any script line. A real detail about their business is what makes the video feel made for them.

- **Where to look**, public pages only: the listing itself, their website (home, about, services or products, contact), their Google Business Profile and reviews, their public social pages, and news or press about them. Never sign in anywhere, and never look up private people.
- **If the listing hides the company name**, use only what the listing says. Don't guess who they are from a logo, a phone number or an email domain unless the user says to.
- **Write a fact table.** One row per fact: what it is, and where it came from (the page URL, or "the listing"). A fact without a source is not a fact.
- **Write an "I couldn't confirm" list.** Anything you looked for and didn't find, or found in only one weak place: team size, revenue, who decides, which platform their site runs on, whether a page is old. Say what you checked.
- **Pick at most one finding** for the video (beat 5): something on their site or profile that is checkably true and relevant to the job, like a slow page, a broken form, no way to book, no reviews answered. If there's none, skip the beat. Never invent a problem.

The script and the message use only facts from the table or the proof file. Everything on the "couldn't confirm" list stays out of them.

## Step 3: Pick the proof

- Pick **one proof line** for the opening: the result from the proof file that best matches the kind of work. If none fits, use the applicant's strongest general result. If there are no checkable results, use what a customer can do on their best live project.
- Pick **two or three projects** to show, best match first. When the listing names a platform (WordPress, Shopify, Webflow, n8n), lead with projects on that platform.
- Private work (client dashboards, automations under NDA) is shown as a drawn flowchart and said that way: "I can't show this live because it's private to a client, so I've drawn it out."

## Step 4: Write the script

Spoken lines go beside screen cues in square brackets. Plain, spoken words: contractions, short sentences, no buzzwords. Use the beats in this order:

1. **[Their listing]** Hi, name, what they do in one line, and that they came across this listing. One confident line ("this is what I do all day").
2. **The need and the proof.** "So it looks like you're looking for [paraphrased need]." Then the proof line: "I actually have a client, [type of business, no name unless allowed], that [result]."
3. **The turn.** "Now I know that's all talk, so let me show you."
4. **[Their own site or portfolio]** Ten seconds. What it is, one thing worth noticing.
5. **[Their site, only with a real finding]** One or two sentences on the finding from step 2, and what to do about it. Skip this beat when there is no real finding.
6. **[Project tabs]** Per project: who the business is, what their customers can do on the site, what the applicant did, the result if real. When the proof line already named this project, open with "this is the one I mentioned earlier" instead of repeating the result.
7. **[Their listing]** Answer only the video questions, one line each: "Now you asked about...", "You also asked about...". Everything else goes in the message, with no "it's in my message" line for each.
8. **The close.** A rough timeline if it fits, an invite to a short call to scope what they actually need, a friendly sign-off.

Timing for a two-minute pitch: about 15 seconds on beats 1 to 3, 75 on the work, 20 on answers, 10 on the close. Cut biography before you cut proof.

## Step 5: Check the timing

Save the script as `pitch.md` and run:

```bash
python3 <skill>/scripts/pitch_timer.py pitch.md --wpm 150 --target 120
```

It prints seconds per screen cue and the total, and flags any cue over 40 seconds. Trim until it passes. If the applicant gave a real recording of themselves, use its pace.

## Step 6: Plan the recording

Turn the script into a plan the user can follow without thinking while the camera runs. See `references/recording.md` for the full checklist.

- **Tabs to open, in order.** One tab per screen cue, left to right, in the order the script uses them. A cue used twice (like the listing at the start and the end) is one tab you return to. Give each tab its exact URL or file.
- **What's on screen for each beat.** A short table: beat, tab, where the page should be scrolled to, what to point at or hover, and roughly how many seconds. Private work shown as a drawn flowchart gets its own tab.
- **Pre-record checklist.** Notifications off (system do-not-disturb, chat apps quit or muted), only the planned tabs open, no private tabs or bookmarks bar showing, no client data or other clients' names on screen, no email inbox or messages visible, signed out of anything not in the plan, the browser zoomed so text is readable, a quiet room and a quick sound test.
- **Logged-in views.** If a beat needs a dashboard or admin screen, check what it shows before recording. If it shows anyone else's data, use a demo account, a screenshot with the data blurred, or the flowchart instead.

## Step 7: Write the message

- The video link first, as `[video link]` until the user has it.
- Follow every application rule from step 1 (start keyword, format, length).
- Answer the text-only questions in one or two lines each.
- Price: only if the user has a written pricing rule. Otherwise, "I'll give you a real figure once I've scoped out what you actually need."
- No sign-off block with phone numbers or email unless the platform allows and the user asks.
- Under 150 words unless the listing asks for more.

## Step 8: Plan the follow-ups

Six follow-ups, on days **5, 10, 15, 21, 28 and 42** after the application was sent. Stop at the first reply of any kind, a "no" included, and when the listing closes.

1. Work out the dates:

```bash
python3 <skill>/scripts/followup_dates.py 2026-12-01 --weekdays --ics followups.ics --title "Follow up: bakery store"
```

It prints each follow-up's date and which is next, and `--ics` writes a calendar file with one all-day reminder per follow-up. `--weekdays` moves dates that land on a weekend to the Monday. It only writes a file; importing it into a calendar is the user's choice.

2. Draft six short messages, using `references/follow-ups.md`. Each one is under 50 words, says something the earlier ones didn't, and ends with an easy question. They get shorter and lighter over time; the last one closes the loop politely.
3. If the user sent an extra message in between, count it, and keep the gap of the schedule after their last message, so two never land close together.

These are drafts for the user to send by hand on each date. The skill never sends them.

## Rules

- Every claim comes from the proof file, the listing or the sourced fact table. A missing fact is a note to the user, outside the copy, never a guess.
- Drafts only: never send, submit, apply, book or sign in on the user's behalf.
- No client names unless the proof file says they may be named.
- No "I hope this message finds you well", no "I'm passionate about", no em dashes.
- Read the finished script aloud once, or ask the user to. Anything they trip on gets rewritten.

## Output

1. A short read of the listing (need, kind, questions split, rules, red flags).
2. The company research: the fact table with a source for each fact, and the "I couldn't confirm" list.
3. The script with screen cues.
4. The timer result.
5. The recording plan: tabs in order, what's on screen for each beat, and the pre-record checklist.
6. The message.
7. The follow-up dates (script output) and six follow-up drafts, plus the `.ics` file if the user wants it.

`references/example.md` shows a full run on a made-up listing.
