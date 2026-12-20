# 6 · Subscriptions

**Charge for Pro and Family through the App Store and Google Play, and unlock features only from the stores' receipts. About 2 weeks. The stores keep a share of each payment.**

<br>

## Why

Pro and Family exist today as designs. Choosing a plan records the choice and charges nothing. Paid features (unlimited Finlio Chat, MCP, statements) need real payments that can't be faked.

<br>

## The plans

From `src/lib/plans.ts`, with a 7-day free trial on both.

| Plan | Monthly | Yearly |
|---|---|---|
| Pro | ₹199 | ₹1,599 |
| Family, 2 people | ₹299 | ₹2,399 |
| Family, 4 people | ₹399 | ₹3,199 |
| Family, 6 people | ₹499 | ₹3,999 |

These are placeholder prices. Confirm them before creating the store products.

<br>

## How it will work

```mermaid
flowchart LR
  app["App: choose Pro"] --> store["App Store or Google Play<br/>takes the payment"]
  store --> receipt["Receipt"]
  receipt --> server["Finlio server<br/>checks it with the store"]
  server --> db[("Supabase<br/>entitlement")]
  db --> app
  db --> chat["/api/chat<br/>Pro limit"]
  db --> mcp["/mcp<br/>Pro only"]
```

<br>

## Steps

1. Create the subscription products in App Store Connect and the Play Console, with the trial.
2. Add in-app purchases to the app. A service like RevenueCat handles both stores and receipts in one place; compare it with the stores' own libraries before choosing.
3. Check every receipt on the server, and store the entitlement in Supabase.
4. Unlock features only from that entitlement. **Never from the plan saved in the profile**, which anyone can change.
5. Handle renewals, cancellations, refunds and family sharing from the stores' notifications.
6. Update the pricing page and the refund policy to match.

<br>

## Risks

- **Store commission.** Both stores keep a share of subscription payments; check the current rates and their small-business programmes.
- **Web payments.** Paying on the website needs its own processor, such as Razorpay, and its own receipts. Leave it until the stores work.

<br>

## Done when

- [ ] A test purchase on each store unlocks Pro within a minute
- [ ] Cancelling ends Pro at the end of the period
- [ ] Changing the profile's saved plan unlocks nothing
