---
name: testimonial-finder
description: Reads call transcripts, reviews and messages and pulls out the kind things customers said about working with someone, word for word, then drafts the message asking to share them. Use when someone needs testimonials, social proof or customer quotes, or has recorded calls and wants to find the good parts.
---

# Testimonial Finder

A Claude skill by [xolovetee](https://xolovetee.com/?utm_source=github&utm_medium=readme&utm_campaign=testimonial-finder).

Customers say their best lines on a call, not in a review form. This finds those lines, and can draft the message asking to share them.

## What they need

Any of these: call transcripts, saved emails or messages from customers, survey answers, reviews.

## Set it up (once)

Ask these, all together:

1. What name are you on your calls?
2. Where are your transcripts and messages?
3. What are you selling now? I'll match quotes to it.
4. Has anyone already said yes to being quoted? Anyone I should skip?
5. Where should I keep the list? In the regular Claude app, files may not carry over to a new chat, so give it to them as a download and ask for it next time.

## Find them

1. **Read each transcript all the way through.** Don't search for "amazing" and stop. The best line is usually plain and specific.
2. **Only the customer's words.** Never something the owner said about them. If the names look mixed up, mark it CHECK WHO.
3. **Look for five kinds:**
   - **What changed:** life before, life now
   - **A result** they can point to: a number, a date, a thing they did
   - **A doubt they had** and how it turned out
   - **What it's like** to work with this person
   - **Telling others:** "I tell everybody about you"
4. **Leave out** polite talk ("great, thanks"), compliments about something else, and praise before any work happened.
5. **Copy the exact words.** Fix nothing. If you leave something out of the middle, show it with "...", keep the pieces in the order they were said, and never let it change the meaning.
6. **Keep the lines around it.** Write down what was asked and what came next. If the praise came with a complaint, say so.

If you can run Python, prove the quotes are exact, from this skill's folder:

```
python3 scripts/quote_check.py quotes.md TRANSCRIPTS_FOLDER
```

## The list

```
## 1. [two or three words to find it by]
> "[their exact words]"

- **Who:** [name, and what they bought]
- **Where:** [date and type of call, the time, and what they were asked]
- **Kind:** [one of the five kinds]
- **Use it for:** [the page, email or post it fits]
- **Asked:** not yet
```

Best first. A specific line from a real result beats a big compliment. Tell them how many calls you read, and which ones you couldn't.

## Ask to share it

Offer to draft a short message for any of them. The owner reads it and sends it.

> Hi [first name], you said something on our [date] call that I'd love to share: "[their exact words]" Would you be okay with me using it on my website and social media? I can use your full name, your first name only, or no name at all, and you can change the words if you want. Totally fine to say no.

Then update the list:

| Asked | What to write down |
|---|---|
| Not yet | |
| Waiting | The date they were asked |
| Yes | What name to show, the final words, and where the yes is saved |
| No | Take it off the list, and don't draft another message |

## Rules

- **Never write, improve or combine a testimonial.** If the customer changes the words, use their version.
- Save the list where they said, and nowhere else.
