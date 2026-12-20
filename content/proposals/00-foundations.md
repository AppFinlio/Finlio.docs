# 0 · Foundations

**Buy the domain, set up Finlio email, open the store accounts and finish the legal pages. About ₹11,000 a year plus ₹2,425 once.**

<br>

## Why

Everything public needs these first. The App Store and Google Play ask for a support email, a privacy policy and a developer account. Sign-in emails need a domain. The legal pages are drafts until they name who runs Finlio.

<br>

## What's already built

- The website's privacy, terms and refund pages, written and marked as drafts until four facts are filled in (`LEGAL` in `Finlio/src/lib/legal.ts`).
- A proprietary `LICENSE` in every repo, in the name of Gokulakrishnxn.
- Slots for every address the site needs: contact, legal and hiring.

<br>

## Steps

| # | Step | Cost | Where |
|---|---|---|---|
| 1 | Buy the domain, for example `finlio.app` | about US$14 a year | Cloudflare Registrar |
| 2 | Forward `hello@`, `privacy@`, `careers@` and `security@` to one inbox | Free | Cloudflare Email Routing |
| 3 | Choose a mailbox to reply from those addresses | Check current prices | Zoho Mail or Google Workspace |
| 4 | Apple Developer Program | US$99 a year | Apple Developer app (required in India) |
| 5 | Google Play Console | US$25 once | play.google.com/console |
| 6 | Decide who owns Finlio: you, or a company | Lawyer's fee | Updates `LICENSE`, `LEGAL.operator` and both store accounts |
| 7 | Fill in `LEGAL`: operator, email, courts, start date | – | `Finlio/src/lib/legal.ts` |
| 8 | Have a lawyer read the privacy, terms and refund pages | Lawyer's fee | – |
| 9 | Put the addresses into the website | – | `LEGAL.email`, `HIRING_EMAIL` in `Finlio/src/lib/team.ts`, the footer's "Contact us" |

<br>

## Decisions to make

- **Individual or company?** An Apple organization account needs a D-U-N-S number. An individual account shows your legal name as the seller.
- **Which domain?** `.app` needs HTTPS, which every host gives anyway. `.com` costs about US$10.46 a year.

<br>

## Risks

- Apple's identity checks for an Indian developer account can take days or weeks. Start early.
- Store accounts are hard to move later. Open them under the owner you'll keep.

<br>

## Done when

- [ ] `hello@` receives mail and can reply
- [ ] Both developer accounts are active
- [ ] The legal pages no longer say "draft"
- [ ] The owner's name is the same in `LICENSE`, the legal pages and both stores
