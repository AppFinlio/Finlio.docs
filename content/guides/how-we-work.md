# How we work

**Four product repos, one way of shipping.**

<br>

## The repos

| Repo | What's in it | Built with | Ships to |
|---|---|---|---|
| [Finlio](https://github.com/AppFinlio/Finlio) | The website: home, pricing, changelog, MCP, join and legal pages | Next.js 16 | The web |
| [Finlio.ios](https://github.com/AppFinlio/Finlio.ios) | The app, for iPhone work | Expo SDK 58, React Native | App Store |
| [Finlio.android](https://github.com/AppFinlio/Finlio.android) | The app, for Android work | Expo SDK 58, React Native | Google Play |
| [Finlio.dashboard](https://github.com/AppFinlio/Finlio.dashboard) | The dashboard | Next.js 16 | The web |
| [Finlio.docs](https://github.com/AppFinlio/Finlio.docs) | These docs: the guides and the proposals | Markdown and HTML | [finliodocs.netlify.app](https://finliodocs.netlify.app/) |
| [.github-private](https://github.com/AppFinlio/.github-private) | The organization's profile page | Markdown | Members only |

The original combined project, [Gokulakrishnxn/appfinlio](https://github.com/Gokulakrishnxn/appfinlio), keeps the full history and the wiki. New work happens here, in AppFinlio.

<br>

## How the parts connect

```mermaid
flowchart LR
  site["Website<br/>Finlio"] -- "Try the dashboard" --> dash["Dashboard<br/>Finlio.dashboard"]
  dash -- "Logo, Help" --> site
  ios["App<br/>Finlio.ios"] -. "same code" .- android["App<br/>Finlio.android"]
  ios --> cloud[("Cloud copy<br/>Supabase")]
  android --> cloud
  dash -. "planned" .-> cloud
```

- The website and dashboard link to each other through two settings: `DASHBOARD_URL` in the website and `WEBSITE_URL` in the dashboard. Both stay empty until each is hosted.
- The dashboard's data has the same fields as the app's cloud copy, so the two can share it once accounts exist.

<br>

## The two app repos

iPhone and Android share one Expo codebase. Finlio.ios and Finlio.android hold the same app, so a change to the app goes into **both**, as the same commit.

1. Make the change in the repo for the platform you're working on.
2. Bring the same commit into the other repo:

   ```bash
   git remote add android https://github.com/AppFinlio/Finlio.android.git   # once
   git fetch android
   git switch -c my-change android/main
   git cherry-pick <commit>
   git push -u android my-change
   ```

3. Open a pull request in each repo, and merge both once their checks pass.

Only the README, the build check and store details differ between the two.

<br>

## Every change, the same way

1. **Branch** from `main`: `git switch -c feat/savings-goals`.
2. **Commit** in small steps. Messages follow the [writing guide](writing-style.md#commits-and-pull-requests).
3. **Push** and open a pull request into `main`. Fill in the template.
4. **Check.** Every repo runs its checks on every push. Merge only when they're green.
5. **Merge**, then delete the branch.

> [!NOTE]
> On GitHub's free plan, private repos can't block direct pushes to `main`, so this is a habit we keep, not a rule GitHub enforces.

<br>

## Authorship

Every commit is by **Gokulakrishnxn**, using the GitHub no-reply address, with no co-author line.

```bash
git config user.name "Gokulakrishnxn"
git config user.email "219193621+Gokulakrishnxn@users.noreply.github.com"
```

<br>

## Checks

| Repo | On every push |
|---|---|
| Finlio | Lint, build |
| Finlio.ios | Expo versions, types, lint, iOS bundle |
| Finlio.android | Expo versions, types, lint, Android bundle |
| Finlio.dashboard | Lint, 16 tests, build |
| Finlio.docs | The HTML matches the Markdown in `content/` |

If the Expo version check fails, Expo has released a patch. Run `npx expo install --fix`, commit `package.json` and `package-lock.json`, and bring the same commit into the other app repo.

<br>

## Releasing

| Part | How |
|---|---|
| Website, dashboard | Merge to `main`; the host deploys it. See [hosting](../proposals/01-hosting-and-costs.md) |
| App | `npx eas-cli@latest build --platform ios` (or `android`), then `submit`. Small fixes can go out with `eas update` |
| Docs | Build with `build.py`, commit, and merge to `main`; Netlify deploys it |

<br>

## Rules that never bend

- Never commit keys, passwords, `.env` files or anyone's real financial data.
- Only public keys go in the app. Secret keys live on a server.
- Security problems are reported privately. See [security](security.md).
