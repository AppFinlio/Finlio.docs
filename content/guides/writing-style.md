# Writing at Finlio

**Say less, and make every word count.**

Everything Finlio writes, from a README to a proposal, should feel like the product: calm, clear and confident. This guide is how.

<br>

## The voice

| We are | So we write | Not |
|---|---|---|
| Clear | "Finlio Chat answers from your own numbers." | "Leverage AI-powered insights to optimise your financial journey." |
| Calm | "The cloud copy is off until Supabase is set up." | "Heads up!! Cloud sync won't work yet 🚨" |
| Confident | "Gemini costs about ₹37 per busy user a month." | "Costs could potentially be somewhat low." |
| Human | "You can undo it right after." | "The operation is reversible within the session." |

<br>

## Seven rules

1. **Lead with the outcome.** The first line says what it is or what was decided. Background comes after, if at all.
2. **One idea per paragraph.** Three sentences at most. Under 25 words each.
3. **Plain words.** "Use", not "utilise". "Money coming in", not "inflows". Explain a term like SIP or EMI the first time.
4. **Numbers, not adjectives.** "16 tests", "₹1,846 a month", "7-day trial". Never "many", "cheap" or "fast".
5. **Show structure.** Steps are a numbered list. Comparisons are a table. A flow is a diagram. Never a wall of text.
6. **Leave room.** White space is part of the design. Separate major sections with `<br>`.
7. **Nothing extra.** No exclamation marks, no emoji, no hype ("seamless", "revolutionary", "simply"), no "please note".

<br>

## Names

Use these exactly, everywhere.

| Say | Not |
|---|---|
| Finlio | FinLio, finlio app, the Finlio |
| Finlio Chat | the chatbot, AI chat, Finlio AI |
| the app | the mobile application |
| the dashboard | the web app, the admin |
| the website | the landing page, the marketing site |
| the cloud copy | cloud sync, backup |
| Pro, Family | Premium, Plus |

<br>

## Numbers and money

- Rupees with Indian grouping: **₹1,00,000**, not ₹100,000.
- Short forms in tight spaces: **₹1L**, **₹2.5Cr**, **₹18k**.
- Dates as **15 December 2026**. In code and files, `2026-12-15`.
- Say what an estimate rests on: "about ₹2,150, at 10 messages a day".

<br>

## Shapes

| For | Use |
|---|---|
| A README | The template below |
| A decision or plan | A proposal: the decision and its cost first, then why, steps, risks and "done when" |
| A how-to | Numbered steps, one action each |
| A comparison | A table, sorted by what matters most |
| How parts connect | A Mermaid diagram |

<br>

## The README template

```markdown
<div align="center">

<img src="…logo…" alt="" width="88">

# Finlio <Part>

**<One line: what it does for the person.>**

</div>

<br>

## What it is
Two or three sentences, then a table of what's inside.

## Run it
The fewest commands that work, then a table of the rest.

## How it's built
One line of stack, a folder map, and the one thing to know.

## Settings
What to fill in, where, and what happens until then.

## Licence
```

<br>

## Commits and pull requests

- Commit messages: `type(part): what it does`, in the present tense. `feat(app): add savings goals`.
- Types: `feat`, `fix`, `docs`, `test`, `refactor`, `ci`, `chore`.
- Every commit is by **Gokulakrishnxn**, with the GitHub no-reply address and no co-author line.
- A pull request says what changed in one or two sentences, with before-and-after pictures for anything on screen.

<br>

## Before you publish

- [ ] The first line says what it is or what was decided
- [ ] Every number has a unit and a source or a reason
- [ ] No sentence over 25 words, no paragraph over three sentences
- [ ] Names match the table above
- [ ] Links work
