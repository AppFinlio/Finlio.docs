# What Finlio still needs to build

**Nine proposals, in the order they unlock each other. Together they take Finlio from a working preview to a paid app in both stores.**

Finlio today is a finished front end: the app, the website and the dashboard all work, with sample data. What's missing is the part people can't see: accounts, a server, real AI, payments, and the store launch.

<br>

## The roadmap

```mermaid
flowchart TB
  f["0 · Foundations<br/>domain, email, accounts, legal"] --> h["1 · Hosting<br/>₹2,500 a month"]
  h --> b["2 · Accounts and backend<br/>sign-in, one cloud copy"]
  b --> c["3 · Finlio Chat<br/>with Gemini"]
  b --> m["4 · MCP<br/>ChatGPT and Claude"]
  b --> t["5 · Real transactions<br/>statement import"]
  c --> s["6 · Subscriptions<br/>Pro and Family"]
  m --> s
  f --> l["7 · Store launch<br/>App Store, Google Play"]
  s --> l
  l --> x["8 · Later<br/>family, reminders, prices"]
```

<br>

## The proposals

| # | Proposal | Decision | Rough effort | Monthly cost |
|---|---|---|---|---|
| 0 | [Foundations](00-foundations.md) | Buy the domain, set up email, open developer accounts, finish the legal pages | 1 week, mostly waiting | about ₹900 set aside |
| 1 | [Hosting and costs](01-hosting-and-costs.md) | Cloud Run, Gemini 3.1 Flash-Lite and Supabase Free | 2–3 days | about ₹2,150 at 50 users |
| 2 | [Accounts and backend](02-accounts-and-backend.md) | Switch on Supabase; sign-in on the dashboard; one cloud copy for app and dashboard | 2–3 weeks | Included in 1 |
| 3 | [Finlio Chat with Gemini](03-finlio-chat-with-gemini.md) | A server route that asks Gemini, with a daily cap | 1–2 weeks | Included in 1 |
| 4 | [MCP](04-mcp.md) | A read-only MCP server for ChatGPT and Claude | 1–2 weeks | Almost nothing |
| 5 | [Real transactions](05-real-transactions.md) | Statement import in the app first; bank data later, with advice | 2–3 weeks | Nothing |
| 6 | [Subscriptions](06-subscriptions.md) | App Store and Google Play billing, checked by receipts | 2 weeks | Store commission |
| 7 | [Store launch](07-store-launch.md) | Store listings, testing and review | 1–2 weeks | Covered in 0 |
| 8 | [Later](08-later.md) | Family sharing, email reminders, live prices, more imports | After launch | Varies |

Efforts are rough, for one person working on Finlio full time. Costs are monthly, including 18% GST, at 50 users.

<br>

## The order, in one line each

1. **Foundations first:** nothing public can launch without a domain, email and store accounts.
2. **Then hosting:** every later piece needs somewhere to run.
3. **Then accounts:** chat, MCP and subscriptions all need to know who someone is.
4. **Then what people pay for:** Finlio Chat and MCP are what make Pro worth ₹199 a month.
5. **Then launch:** subscriptions and store review go together.

<br>

## How to read a proposal

Each one opens with the decision and what it costs. Then: why, what's already built, the steps, the risks, and what "done" means. They follow the [writing guide](../guides/writing-style.md).
