# 4 · MCP

**Let people use Finlio from ChatGPT or Claude: a read-only MCP server behind Finlio sign-in. About 1–2 weeks, almost no running cost.**

<br>

## Why

Many people already ask an AI about their lives. MCP lets that AI read their Finlio numbers, with their permission. The AI does the thinking with its own model, so Finlio pays only for a few database reads. The website already promises it at `/mcp`.

<br>

## How it works

```mermaid
sequenceDiagram
  actor You
  participant AI as ChatGPT or Claude
  participant MCP as Finlio /mcp
  participant DB as Supabase
  You->>AI: Add Finlio, sign in once
  You->>AI: "Can I afford a ₹20,000 phone this month?"
  AI->>MCP: get_month_summary
  MCP->>DB: Your rows only
  DB-->>MCP: Spent, budget, left
  MCP-->>AI: The numbers
  AI-->>You: The answer
```

<br>

## The first tools, all read-only

| Tool | Returns |
|---|---|
| `get_month_summary` | Spent, income, budget and what's left, this month or any month |
| `list_payments` | Payments in a date range, with category and amount |
| `spending_by_category` | Totals by category for a period |
| `list_goals` | Goals, saved, target and the monthly amount needed |
| `list_upcoming` | Bills and income due soon |

Adding payments from an AI comes later, once reading has proved safe.

<br>

## Steps

1. Add `/mcp` to the server, using the official MCP TypeScript SDK and the Streamable HTTP transport.
2. Sign-in through OAuth with Finlio accounts, so each AI connection reaches one person's data only.
3. Build the five tools on the same queries as Finlio Chat.
4. Rate-limit each connection, and let people see and remove connections in Settings.
5. Test with ChatGPT and Claude, then update the website's `/mcp` page with the steps.

<br>

## Risks

- **Too much data.** Each tool returns the least that answers the question, never whole tables.
- **A lost connection.** People must be able to cut off an AI's access in one tap.

<br>

## Done when

- [ ] ChatGPT and Claude can each connect, sign in and answer "What did I spend on food this month?"
- [ ] Removing the connection stops access at once
- [ ] No tool can write anything
