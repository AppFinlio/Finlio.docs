# 5 · Real transactions

**Replace the sample month with people's own payments: statement import in the app first, bank data later with expert advice. About 2–3 weeks for import.**

<br>

## Why

Today the app opens with a believable sample month, and people add payments by hand. Finlio becomes useful every day only when it sees real spending without the typing.

<br>

## What's already built

| Part | State |
|---|---|
| Adding and deleting payments by hand | Built, in the app |
| Guessing the category from the name | Built, `src/lib/categorize.ts`: Swiggy is Food, IRCTC is Travel |
| CSV import with column matching, duplicate checks and undo | Built and tested, in the dashboard (`src/lib/dashboard/csv.ts`, `bring-in.ts`) |

<br>

## The three ways in, in order

| Way | What it takes | When |
|---|---|---|
| **1. Statement import** | Share a CSV from the bank's app or email into Finlio | First |
| **2. PDF statements** | Read the bank's PDF, bank by bank | After import works |
| **3. Bank data** | India's Account Aggregator framework, regulated by the RBI | Only with advice |

<br>

## Steps for statement import

1. Bring the dashboard's CSV reader into the app, as shared code.
2. Accept a file from the share sheet or the Files app (`expo-document-picker`, via `npx expo install`).
3. Show the column matching and a preview, as the dashboard does, then import with undo.
4. Turn off the sample month once real payments exist, and say so on Home.

<br>

## On bank data

> [!WARNING]
> Receiving bank data in India goes through the Account Aggregator framework. Using it usually means becoming, or working with, a regulated financial information user. **Get legal advice before building this.** Don't read SMS messages instead: Google Play restricts that permission to a few kinds of app.

<br>

## Risks

- **Every bank's file differs.** Start with the five banks most users have, and test each.
- **Duplicates.** The dashboard's duplicate checks carry over.
- **Privacy.** Statements stay on the phone, and in the cloud copy only if sharing is on.

<br>

## Done when

- [ ] A CSV from each of five common banks imports correctly
- [ ] Importing the same file twice adds nothing
- [ ] An import can be undone in one tap
