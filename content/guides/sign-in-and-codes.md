# Sign-in codes

**Finlio has no passwords. A 6-digit code, sent by text or email, signs you in. A fresh code also confirms it's you before anything that can't be undone.**

<br>

## How it works

The codes come from Supabase Auth, which the app already uses for the cloud copy. No other service is involved.

| Moment | The code goes to | Supabase calls |
|---|---|---|
| Sign up or sign in with a phone number | The number, by SMS | `signInWithOtp({ phone })`, then `verifyOtp` with type `sms` |
| Sign up or sign in with email | The address | `signInWithOtp({ email })`, then `verifyOtp` with type `email` |
| Clear all data, Export data, turning off the cloud copy | The account's own phone number, or its email if it has no number | `signInWithOtp` without making an account, then `verifyOtp`. It goes ahead only if the code opens the account that's signed in |
| Change or add a phone number | First the number or email you have now, then the new number | The check above, then `updateUser({ phone })`, then `verifyOtp` with type `phone_change` |
| Change or add an email | First the number or email you have now, then the new address | The check above, then `updateUser({ email })`, then `verifyOtp` with type `email_change`. With Secure email change, a code also goes to the current email |

- **Signing in never makes an account.** Only "Sign up" does, so a mistyped number can't start a new one.
- **Codes are 6 digits and last 10 minutes.** Another can be sent after a minute, and the app counts that minute down.
- **iPhone and Android fill the code in** from the text or email, when you tap the suggestion above the keyboard.

<br>

## Confirming it's you

```mermaid
sequenceDiagram
  actor You
  participant App
  participant Supabase
  You->>App: Clear all data
  App->>You: "Clear all data?" Clear
  App->>Supabase: Send a code to your own number
  Supabase-->>You: Your Finlio code is 482913
  You->>App: 482913
  App->>Supabase: Check the code
  Supabase-->>App: The same account
  App->>App: Clears your data
```

Close the sheet and nothing happens. A wrong or expired code says so, and asks for the right one.

> [!NOTE]
> With nobody signed in, or before the cloud is connected, there's nowhere to send a code. The confirm dialogs work as they did, and the sign-in screens are a preview where any 6 digits let you in.

<br>

## In the app

The same files are in [Finlio.ios](https://github.com/AppFinlio/Finlio.ios) and [Finlio.android](https://github.com/AppFinlio/Finlio.android).

| File | What it does |
|---|---|
| `src/lib/cloud/account.ts` | Sends and checks codes, and turns Supabase's errors into plain messages |
| `src/components/auth/code-entry.tsx` | The 6 boxes, autofill, the error under them, and "Send a new code" |
| `src/app/auth/phone.tsx`, `email.tsx` | Signing up and in |
| `src/components/auth/verify-sheet.tsx` | The "Confirm it's you" sheet |
| `src/app/auth/change.tsx` | A new phone number or email |
| `supabase/config.toml` | The same settings for a local Supabase |
| `supabase/templates/` | The emails, which show the code itself |

<br>

## Set up Supabase

Do these once in the Supabase project, under **Authentication**.

1. **Email templates.** Paste the files from `supabase/templates` into **Magic Link**, **Confirm signup** and **Change Email Address**. Each shows `{{ .Token }}`, the code, rather than only a link.
2. **Email codes.** In **Sign In / Providers → Email**, set the code to expire after 600 seconds. Leave **Secure email change** on: the app asks for the codes sent to both addresses.
3. **Phone.** Turn on **Phone** and choose an SMS provider: Twilio, Twilio Verify, MessageBird, Vonage or Textlocal. Set the SMS code to 6 digits and 600 seconds, and the message to:
   `Your Finlio code is {{ .Code }}. It expires in 10 minutes. Don't share it with anyone.`
4. **Test numbers.** While testing, add numbers with a fixed code and an end date, such as `919999999999` with `123456`. No text is sent to them. Supabase only uses test numbers while an SMS provider is on.
5. **Your own email server.** Before launch, set up custom SMTP. Supabase's own email only sends to your team's addresses, a few an hour.
6. **Indian numbers.** Texts to India need a DLT-registered sender ID and message template. The message in step 3 has to match the registered template.

> [!TIP]
> To try it before any of this, run Supabase locally with `supabase start` in the app repo. `supabase/config.toml` already has the code settings, and a commented test number to turn on.

<br>

## Test it on a phone

1. Put the project's address and publishable key in the app's `.env`, and make a development build.
2. Sign up with the test number, and enter its fixed code.
3. In your profile, try **Export data**, **Clear all data** (then close the sheet), and turning **Share data to cloud** on and off.
4. Change the **Phone number**, then add an **Email**, and change it again: that one asks for two codes.

<br>

## What can go wrong

| You see | Why |
|---|---|
| "That code is wrong or has expired" | A typo, or it's over 10 minutes old. Send a new one |
| "No Finlio account uses this yet" | "Sign in" with a number or email that never signed up |
| "Too many codes have been sent" | Supabase's limit on texts or emails an hour. Wait, or raise it under **Rate Limits** |
| "Finlio couldn't text this number" | The SMS provider refused it. Check its logs, and DLT for Indian numbers |
| "Signing in with a phone number isn't open yet" | Phone isn't turned on in Supabase |
