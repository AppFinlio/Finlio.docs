# Security

**Finlio holds people's money data. We protect it as if it were our own.**

<br>

## Reporting a problem

Tell the owner, [@Gokulakrishnxn](https://github.com/Gokulakrishnxn), privately: a direct message, or a private email once `security@` exists. Include:

- what the problem is, and where
- how to reproduce it
- what someone could do with it

> [!IMPORTANT]
> Never put a security problem in an issue, a pull request or a commit message, even in a private repo. Issues are seen by everyone with access.

<br>

## What counts

| Area | Examples |
|---|---|
| Accounts and sign-in | Reaching someone else's data, keeping a session after sign-out |
| The cloud copy | A gap in Supabase's row level security, rules that let one person read another's rows |
| Keys and secrets | A secret key in the code, in the app or in a build log |
| The app | Data left on the phone after "Clear all data" |
| The dashboard | Data leaking out of the browser |
| Finlio Chat and MCP | Sending more of a person's data to Gemini or another AI than an answer needs |

<br>

## How Finlio protects data today

- **On the phone:** payments and goals stay in the app's own files. The sign-in session is in the phone's secure storage.
- **In the cloud:** the cloud copy is off by default. Row level security lets a signed-in person reach only their own rows.
- **In the dashboard:** data stays in the browser. Nothing is sent anywhere.
- **Banks:** Finlio doesn't connect to banks, and never asks for a bank password, PIN or OTP.

<br>

## Rules for everyone with access

1. Never commit secrets. If one slips in, rotate it first, then remove it.
2. Only publishable keys in the app. Service-role keys and the Gemini key live on the server.
3. Use made-up numbers in issues, screenshots and tests. Never real ones.
4. Turn on two-factor authentication for your GitHub account.
5. Send Gemini only what an answer needs: amounts, categories and dates. Never names, account numbers or notes.
