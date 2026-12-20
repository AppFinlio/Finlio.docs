# What's changed

**Every change to how Finlio is built and shared, newest first.**

<br>

## 20 December 2026

- **Sign-in codes.** The app signs you in with a 6-digit code by text or email, with no password. Clear all data, Export data, turning off the cloud copy and changing your phone number or email each ask for a fresh code first. Built on Supabase Auth, in Finlio.ios and Finlio.android. See [Sign-in codes](guides/sign-in-and-codes.md).
- **Finlio Docs.** The guides and proposals are now this site, at [finliodocs.netlify.app](https://finliodocs.netlify.app/), written in [Finlio.docs](https://github.com/AppFinlio/Finlio.docs): search, light and dark themes, and diagrams. Pages are written in Markdown and built into HTML. `.github-private` keeps only the organization's profile page.
- **The dashboard has its own repo.** [Finlio.dashboard](https://github.com/AppFinlio/Finlio.dashboard) holds the dashboard, its 16 tests and a lint, test and build check. Its logo and Help link to the website once `WEBSITE_URL` is set.
- **Finlio moved to the AppFinlio organization.** Five repos now: [Finlio](https://github.com/AppFinlio/Finlio) for the website, [Finlio.ios](https://github.com/AppFinlio/Finlio.ios) and [Finlio.android](https://github.com/AppFinlio/Finlio.android) for the app, Finlio.dashboard and Finlio.docs. The original `Gokulakrishnxn/appfinlio` keeps the full history and the wiki.
- **The website stands on its own.** The Finlio repo holds only the landing website. Its dashboard links show "Coming soon" until `DASHBOARD_URL` is set.
- **Expo SDK 58 patches.** `@expo/ui` 58.2, `expo` 58.1.4, `expo-blur` 58.0.7, `expo-router` 58.1.1 and `react-native-worklets` 0.13.3, in both app repos and the original project. The check that packages match the SDK had started failing without them.
- **Every repo has the same basics.** A README in the [writing style](guides/writing-style.md), bug and feature forms, a pull request template, code owners, and Dependabot security updates.

<br>

## 17 December 2026

- **Hosting proposal.** Finlio can run for 50 users for about ₹2,150 in a busy month, under the ₹2,500 budget. See [Hosting and costs](proposals/01-hosting-and-costs.md).

<br>

## 15 December 2026

- **The website on Next.js 16.** Next.js 16.5.2 and React 19.3.1. The website's known vulnerabilities went from 2, one of them high, to none.
- **Dependabot security updates,** with a new check in the app's build that every package matches the Expo SDK.
- **The wiki,** written beside the code and copied to GitHub's wiki.
- **Issue forms and a fuller pull request template.**
- **A code of conduct, a security policy and the animated logo** in the README.
- **Finlio's proprietary licence.** The code can be read on GitHub, but not copied, run or shared without permission.

<br>

> [!TIP]
> Each change was a pull request or a commit by Gokulakrishnxn. The original project's pull requests are numbered 1 to 9, from the licence to the Expo patches.
