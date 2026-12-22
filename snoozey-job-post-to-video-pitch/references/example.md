# Example run (made-up listing)

Everything here is invented: the bakery, its pages, the applicant and the proof. The `.example` addresses don't exist. The timer and follow-up dates are real output from the scripts.

## The listing

> We're Crumb & Co., a small bakery with two shops. Our website is old and we can't take online orders. Looking for someone to rebuild it on Shopify and help us show up on Google. Please start your reply with "croissant". How would you approach this? What's your rate? Are you available 10 hours a week?

## Read

- Need: a new store where people can order online, and to be found on Google.
- Kind: store plus local SEO. Platform named: Shopify.
- Video questions: approach. Text questions: rate, availability.
- Rules: start the message with "croissant".
- Red flags: none.

## Company research

| Fact | Source |
|---|---|
| Crumb & Co. is a bakery with two shops | the listing |
| The two shops are on Mill Street and Harbour Road | https://crumbandco.example/visit |
| The menu is a PDF file, linked from the home page | https://crumbandco.example/ (the "Menu" link) |
| No way to order or pay on the site; it says "call to order" | https://crumbandco.example/order |
| Their Google profile for the Mill Street shop has 41 reviews, 4.6 stars | the Google Business Profile for "Crumb & Co. Mill Street" |
| They post new bakes on Instagram most days | https://instagram.example/crumbandco |

**I couldn't confirm:**

- Which platform the current site runs on. The page source had no clear sign.
- Whether the Harbour Road shop has its own Google profile. A search showed only Mill Street.
- How many staff they have, or who will make the decision.
- Whether they deliver or only offer pick-up. The site says neither.

Used in the video: the PDF menu (beat 5). Kept out: everything on the "couldn't confirm" list.

## Script

[Their listing] Hi, I'm Sam. I build websites and the automations behind them, and I came across your listing right here. This is exactly what I do all day.

So it looks like you want people to order from your shops online and find you on Google. I actually have a client, a flower shop, that went from page three to the top five on Google for flowers near them, two months after I rebuilt their store.

Now I know that's all talk, so let me show you.

[Portfolio] This is my site. You can see the work that's live and the services I offer.

[Their site] I had a look at your site too. Your menu is a PDF, so on a phone people have to pinch and zoom to read it. On Shopify every item gets its own page, so it can be ordered and found on Google.

[Flower shop store] This is the flower shop I mentioned. Customers can order a bouquet, pick a delivery day and pay right there, and I set up the payments too.

[Dental clinic site] And this is a dental clinic. Patients book a visit straight from the homepage, and that's where most of their new patients come from now.

[Their listing] Now you asked how I'd approach this. I'd start with your best sellers and how people order today, build the store around that, then set up your Google profile for both shops.

I'd love to help. Let's hop on a quick call and scope out what you actually need. Have a great day.

## Timer

`python3 scripts/pitch_timer.py pitch.md --wpm 150 --target 120`

```
   34s    86 words  [Their listing]
    6s    16 words  [Portfolio]
   17s    43 words  [Their site]
   11s    27 words  [Flower shop store]
   10s    25 words  [Dental clinic site]
   21s    53 words  [Their listing]
----------------------------------------
  100s  total at 150 wpm (target 120s)
OK
```

## Recording plan

**Tabs to open, in order:**

1. The listing
2. Portfolio: https://sam-builds.example
3. Their site: https://crumbandco.example/ (with the PDF menu open in the same tab, ready to click)
4. Flower shop store: https://flowershop.example
5. Dental clinic site: https://dentalclinic.example

**On screen for each beat:**

| Beat | Tab | Start at | Point at | About |
|---|---|---|---|---|
| Hello, the need, the proof line | 1. Listing | the job title | the line "we can't take online orders" | 34s |
| Who I am | 2. Portfolio | the top | the list of live work | 6s |
| The finding | 3. Their site | the home page | click "Menu", the PDF opens, zoom in once | 17s |
| Flower shop | 4. Flower shop | a product page | the delivery-day picker, then the pay button | 11s |
| Dental clinic | 5. Dental clinic | the home page | the "Book a visit" button | 10s |
| Answer and close | 1. Listing | the questions | "How would you approach this?" | 21s |

**Before pressing record:** do not disturb on, chat apps quit, only these five tabs open, bookmarks bar hidden, no inbox or messages anywhere on screen, the flower shop's admin not open (the public store only), zoom at 110 percent, sound test played back. The full list is in `references/recording.md`.

## Message

croissant: here's a two-minute video on how I'd rebuild your store and get both shops found on Google: [video link]

Rate: I'll give you a real figure once I've scoped out what you actually need.
Availability: yes, 10 hours a week works.

## Follow-ups

Sent on 1 December. `python3 scripts/followup_dates.py 2026-12-01 --weekdays --today 2026-12-12 --ics followups.ics --title "Follow up: bakery store rebuild"`

```
Sent Tue 01 Dec 2026. Stop as soon as they reply.
  1  day  5  Mon 07 Dec 2026  past
  2  day 10  Fri 11 Dec 2026  past
  3  day 15  Wed 16 Dec 2026  next
  4  day 21  Tue 22 Dec 2026
  5  day 28  Tue 29 Dec 2026
  6  day 42  Tue 12 Jan 2027
Wrote followups.ics (6 all-day events).
```

Day 5 fell on a Sunday, so `--weekdays` moved it to Monday.

Drafts, to send by hand on those dates. Stop at the first reply.

1. Hi, did you get a chance to watch the short video I made about your store rebuild? Happy to answer anything it raised.
2. Hi, if a call is easier than reading, I can walk you through how I'd start the store in 15 minutes. Would that help?
3. Hi, I saw you post new bakes on Instagram most days. With a Shopify store, each post could link straight to that item's order page. Is the rebuild still open?
4. Hi, is the store rebuild still open, or has it been filled? Either answer helps me plan.
5. Hi, if the timing isn't right yet, no problem. I'm happy to pick up the store whenever it suits you.
6. Hi, this is my last note about the store rebuild, so I'm not crowding your inbox. If it comes back up, I'd be glad to help.

Follow-up 3 uses a fact from the research table, not one from the "couldn't confirm" list.
