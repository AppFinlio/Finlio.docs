# 1 · Hosting and costs

**Run Finlio for 50 users on Google Cloud Run, Gemini 3.1 Flash-Lite and Supabase's free plan, for about ₹2,150 in a busy month, under the ₹2,500 budget.**

<br>

## What gets hosted

```mermaid
flowchart TB
  phone["App"] --> chat
  browser["Browser"] --> pages
  ai["ChatGPT or Claude"] --> mcp
  subgraph run["Google Cloud Run · one Next.js app"]
    chat["Finlio Chat<br/>/api/chat"]
    pages["Website and dashboard"]
    mcp["MCP server<br/>/mcp"]
  end
  chat --> gemini["Gemini API"]
  chat --> db[("Supabase")]
  mcp --> db
  pages --> db
```

The Gemini key stays on the server. The app and dashboard ask `/api/chat`, never Gemini directly.

<br>

## The monthly cost

A busy month: 50 users, 10 chat messages each a day, prices including 18% GST, at ₹97 to the US dollar.

| Service | Plan | Busy month |
|---|---|---|
| Google Cloud Run, Mumbai | Free tier: 2 million requests, 180,000 vCPU-seconds | ₹0 |
| Gemini 3.1 Flash-Lite | US$0.25 in, US$1.50 out, per million tokens | ₹1,846 |
| Supabase | Free: 500 MB, 50,000 monthly users | ₹0 |
| Buffer | Builds, storage, a weaker rupee | ₹300 |
| **Total** | | **₹2,146** |

A normal month, at 3 messages a day, is about ₹850.

<br>

## Gemini models compared

| Model | Per message | 50 users, busy month |
|---|---|---|
| Gemini 2.5 Flash-Lite | ₹0.04 | ₹635 |
| **Gemini 3.1 Flash-Lite** | ₹0.10 | **₹1,846** |
| Gemini 3.5 Flash-Lite | ₹0.15 | ₹2,575 |
| Gemini 3.8 Flash, from 1 January 2027 | ₹0.58 | ₹10,301 |

Each message assumes 2,500 tokens in and 300 out.

<br>

## Other setups

| Setup | Busy month | Fits? |
|---|---|---|
| Cloud Run + Gemini 2.5 Flash-Lite + Supabase Free | about ₹935 | Yes, older model |
| Cloudflare Workers Free + Gemini 3.1 Flash-Lite + Supabase Free | about ₹2,146 | Yes, needs an adapter for Next.js |
| Vercel Pro + Gemini 3.1 Flash-Lite + Supabase Free | about ₹4,435 | No: Vercel's free plan is non-commercial |
| Cloud Run + Gemini 3.1 Flash-Lite + Supabase Pro | about ₹5,008 | No: move to Pro once people pay |

<br>

## Staying within budget

1. Cap Finlio Chat at 10 messages per user per day. With the cap, Gemini can't pass about ₹1,850 a month at 50 users.
2. Send Gemini a summary of the month, not every payment, and keep answers to about 400 tokens.
3. Set Google Cloud budget alerts at ₹1,500, ₹2,000 and ₹2,500. Alerts warn; the cap is what holds the line.

<br>

## After 50 users

| Users | Gemini, busy month | What else changes |
|---|---|---|
| 50 | ₹1,846 | Nothing |
| 75 to 140 | ₹2,770 to ₹5,170 | Cloud Run passes its free tier |
| 200 | ₹7,383 | Supabase Pro, ₹2,862 a month, if not already |
| 500 | ₹18,457 | Raise the chat cap for paying users only |

At ₹37 a busy user, Gemini costs under a fifth of Pro's ₹199 a month.

<br>

## Steps

1. Create a Google Cloud project with billing and budget alerts.
2. Build each Next.js app as a standalone server and deploy it to Cloud Run in Mumbai.
3. Create the Supabase project and run `supabase/migrations`.
4. Point the domain at Cloud Run, and set `DASHBOARD_URL` and `WEBSITE_URL`.

<br>

## Done when

- [ ] The website and dashboard load on the domain over HTTPS
- [ ] Budget alerts are set
- [ ] The first month's bill is within ₹2,500

<br>

## Sources

> [!NOTE]
> Prices as of 17 December 2026: [Gemini pricing](https://cloud.google.com/vertex-ai/generative-ai/pricing), [Cloud Run pricing](https://cloud.google.com/run/pricing), [Supabase billing](https://supabase.com/docs/guides/platform/billing-on-supabase). Vercel, Cloudflare, Google Play and the exchange rate came from web searches. Check them before paying.
