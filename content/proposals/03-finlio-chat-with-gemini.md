# 3 · Finlio Chat with Gemini

**Give Finlio Chat a real AI: a server route that asks Gemini 3.1 Flash-Lite, with a daily cap. About 1–2 weeks, about ₹37 per busy user a month.**

<br>

## Why

Finlio Chat today answers from rules: it knows a few kinds of question. With Gemini it can answer anything about your money, in your words, while the numbers still come from your own data.

<br>

## What's already built

- The chat screens in the app and the dashboard, with suggestions, answer cards and follow-ups.
- Rule-based answers (`src/data/chat.ts` in the app, `src/lib/dashboard/ask.ts` in the dashboard). They become the fallback when Gemini is unavailable.

<br>

## How a question is answered

```mermaid
sequenceDiagram
  actor You
  participant App
  participant Server as /api/chat
  participant DB as Supabase
  participant Gemini
  You->>App: "Where did my money go this month?"
  App->>Server: The question, signed in
  Server->>Server: Under today's limit?
  Server->>DB: This month, by category
  Server->>Gemini: Finlio's rules + a summary + the question
  Gemini-->>Server: The answer
  Server-->>App: The answer
```

<br>

## What Gemini receives

| Sent | Never sent |
|---|---|
| Category totals, amounts, dates | Names, account numbers, notes |
| Budget and goals | The user's email or ID |
| The last few messages of this chat | Other people's data |

<br>

## Steps

1. Add `/api/chat` to the server, holding the Gemini key.
2. Check the user is signed in, and count today's messages: **10 a day** for everyone at first.
3. Build the summary: this month's totals by category, budget, goals, recent payments.
4. Ask Gemini with Finlio's instructions: plain words, rupees, no investment advice, say so when unsure.
5. Keep answers to about 400 tokens. Stream them, so the first words appear at once.
6. Point the app and dashboard chat at `/api/chat`, keeping the rule-based answers as the fallback.
7. Log only counts and costs, never the questions.

<br>

## Risks

- **Wrong numbers.** Gemini must only describe numbers it was given. Test with known months, and compare.
- **Advice.** Finlio isn't a registered adviser. The instructions forbid buy and sell recommendations, as the rule-based chat does today.
- **Cost.** The daily cap is the hard limit. Budget alerts are the warning.

<br>

## Done when

- [ ] 20 test questions get correct, plain answers from known data
- [ ] The 11th message of the day is refused politely
- [ ] A month of 50 users costs under ₹1,850 in Gemini
