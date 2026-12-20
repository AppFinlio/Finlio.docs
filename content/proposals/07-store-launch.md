# 7 · Store launch

**Put Finlio on the App Store and Google Play: identifiers, listings, testing and review. About 1–2 weeks of work, plus review time.**

<br>

## Why

The app builds for both phones today, but it has never been signed or submitted. The website's store buttons say "Coming soon" until it is.

<br>

## Missing before the first build

| What | Where | Note |
|---|---|---|
| iPhone bundle identifier, for example `app.finlio.ios` | `app.json` → `ios.bundleIdentifier` | Can't change after the first upload |
| Android package name, for example `app.finlio.android` | `app.json` → `android.package` | Can't change after the first upload |
| EAS build profiles | `eas.json`, from `npx eas-cli@latest build:configure` | Development, preview and production |
| Developer accounts | [Foundations](00-foundations.md) | Apple US$99 a year, Google US$25 once |

<br>

## The listing

| Item | Ready? |
|---|---|
| App icon and splash | Yes, in `assets/images` |
| Name and subtitle | "Finlio: Talk to your money" |
| Screenshots, 6.9" iPhone and Android phone | To make, from the real screens with sample data |
| Description and keywords | To write, in the [writing style](../guides/writing-style.md) |
| Privacy policy link | Once the legal pages are final |
| App privacy labels, Data safety form | To fill in: nothing collected unless the cloud copy is on |
| Support email | `hello@` |

<br>

## Steps

1. Set the identifiers and create `eas.json`, in both app repos.
2. Build with `npx eas-cli@latest build --platform ios` and `--platform android`.
3. **Test:** TestFlight for iPhone; a closed testing track on Google Play.
4. Write review notes: the app opens with sample data, and how to reach every screen.
5. Submit with `npx eas-cli@latest submit`, answer review questions, and release.
6. Put the store links in `STORE_LINKS` on the website.

<br>

> [!TIP]
> New personal Google Play accounts must run a closed test with a minimum number of testers for two weeks before going public. Start it early, and check the current rule.

## Risks

- **Finance apps get extra review.** Be precise that Finlio gives no investment advice and doesn't move money.
- **The Play testing rule** can add two or more weeks. Start the closed test early.

<br>

## Done when

- [ ] Finlio is live on both stores
- [ ] The website's store buttons link to the listings
- [ ] Crash reports from the first week are read and fixed
