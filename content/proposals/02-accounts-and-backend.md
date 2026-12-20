# 2 · Accounts and backend

**Switch on Supabase, add sign-in to the dashboard, and give the app and dashboard one shared cloud copy. About 2–3 weeks. No extra cost at 50 users.**

<br>

## Why

Finlio Chat, MCP and subscriptions all need to know who someone is. Today the app can sign in, but the cloud is off. The dashboard has no accounts at all, and keeps its own copy of the data in the browser.

<br>

## What's already built

| Part | State |
|---|---|
| App sign-in, a 6-digit code by text or email | Built, in `src/lib/cloud/account.ts`. See [Sign-in codes](../guides/sign-in-and-codes.md) |
| App cloud copy and sync | Built and tested, in `src/lib/cloud/sync.ts`. Off until `.env` is set |
| Database tables and access rules | Written, in `supabase/migrations`, with row level security |
| Dashboard data | Same fields as the app's cloud copy, by design (`src/lib/dashboard/types.ts`) |
| Dashboard storage | One file, `src/lib/dashboard/store.ts`, so moving to accounts changes only that |

<br>

## How it will work

```mermaid
sequenceDiagram
  actor You
  participant App
  participant Dashboard
  participant Supabase
  You->>App: Sign in, turn on "Share data to cloud"
  App->>Supabase: Payments, goals, budget
  You->>Dashboard: Sign in with the same account
  Dashboard->>Supabase: Read the same rows
  Supabase-->>Dashboard: Your payments and goals
  Dashboard->>Supabase: An expense added on the computer
  Supabase-->>App: Arrives on the phone at the next sync
```

<br>

## Steps

1. **Supabase project.** Create it, run the migration, and set the app's `.env` with the address and publishable key.
2. **Codes by email and text.** Connect an email-sending service so codes come from `no-reply@` on the domain, and an SMS provider for phone numbers, with DLT registration for India. The steps are in [Sign-in codes](../guides/sign-in-and-codes.md).
3. **Dashboard sign-in.** Add sign-in pages to the dashboard, using Supabase's client.
4. **Dashboard storage.** Give `store.ts` a second mode: with an account, read and write Supabase; without one, keep the browser copy as today.
5. **More tables.** Add accounts, holdings, loans and budgets to the database, with the same access rules, as the app doesn't need them yet.
6. **Conflicts.** Reuse the app's merge rules (`src/lib/cloud/rows.ts`), so two devices never lose each other's changes.

<br>

## Risks

- **Two copies at once.** Someone with browser data who then signs in needs a clear choice: bring it into the account, or start fresh.
- **Supabase Free pauses** after 7 days of low activity. Daily users keep it awake; move to Pro once people pay.

<br>

## Done when

- [ ] An expense added on the phone appears on the dashboard, and the other way round
- [ ] Signing out of one device doesn't touch the other
- [ ] One person can never read another's rows (tested against the database)
