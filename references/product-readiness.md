# Product readiness: what a finished screen can still hide

Use when the interface you design or build has accounts, saved data, payments, uploads or an AI feature, or when someone asks whether an app is ready to launch. A screen can look finished while the product behind it charges twice or shows another person's data. Pick the rows that apply, and test only projects you are authorized to test, in a test environment with test accounts.

This is a design and engineering check. It does not replace a security audit or legal advice; say so in the handoff.

## 1. Settle the decisions before the first screen

For a new product, write these down in the project's existing docs, or in one short file when it has none. Four templates nobody maintains are worse than one page people read.

- **Product:** who it is for, the problem, what the first version includes, what waits, and how you will know it works.
- **Design system:** tokens, components and tone (`DESIGN.md`, see `direction-and-systems.md`).
- **Architecture:** where data and files live, who can read them, which outside services are involved.
- **Agent instructions:** commands, conventions and limits the coding agent must follow.

## 2. Trust boundary

Hiding a button is presentation. The server decides.

| Area | Try | Expected |
|---|---|---|
| Ownership | For each operation (read, edit, delete, export), replace a record ID with one from a second test account | Rejected every time, with no hint about the other record |
| Roles | Open an admin route signed out and as a normal user; add a role or unknown field to sign-up or edit | Rejected on the server; only allowed fields are stored |
| Data | Read each table signed out and as another account | Row-level rules, or the equivalent, deny it |
| Secrets | Search the published bundle and the Git history for private keys | None. A key that was exposed gets rotated; deleting the file is not enough |
| Payment | Change the price, send a negative quantity, reuse a coupon in parallel requests, send an unsigned payment notice | The server computes the total, redeems once and verifies the notice with the provider |
| Input | Markup in a name, query syntax in a search, a file with a misleading extension | Escaped, parameterized, checked by actual type and size |
| Access | Repeat wrong codes and passwords | Attempts are limited and the person can still recover the account |
| Mass sign-up | Create many accounts from one script and copy content with each | Sign-ups and copies are limited on the server; a CAPTCHA alone is not the limit |
| Assistant | Ask it to ignore its instructions or show other people's records | It can only reach what the signed-in person can reach |
| Failure | Force a server error | A useful message, no stack trace, query or key |

Design the visible side of each rejection too: say what happened, keep what the person typed and offer the next step.

## 3. Speed people notice

Measure first, on a mid-range phone and a slow connection, then fix the largest delay. A long list of optimizations applied blindly adds parts to maintain.

1. **Response:** acknowledge every tap at once. Update optimistically only when the action can be undone cleanly on failure; never for payments.
2. **Loading:** a skeleton with the final geometry, reserved image dimensions, partial content as it arrives, AI answers streamed.
3. **Weight:** images in a modern format at the size shown, off-screen images deferred, few font weights, code split by route, third-party scripts after the main content.
4. **Requests:** debounce search, drop duplicate calls, run independent ones in parallel, paginate, ask only for the fields shown, set timeouts.
5. **Data:** remove one-query-per-row loops, index the common filters, keep the server close to the database.

Add caches, queues, extra instances or tracing only when a measurement points to them. Record the same metric before and after.

## 4. Spending limits for paid services

A product that calls AI or usage-billed services needs a ceiling before it needs a free plan.

- Set a hard spending cap at each provider that offers one. An alert does not stop anything; where no cap exists, build and test an off switch.
- Limit usage per person per day, output length, history sent with each message, retries and function duration. Check that no function can trigger itself endlessly.
- Route simple tasks to a cheaper model after comparing quality on the same inputs. Reuse identical answers only when they contain no personal data.
- Use one key per project, restricted by service and origin.
- Estimate cost per active person at normal use and at the worst allowed use.

Design the limit as a state: what ran out, when it returns, and what still works.

When comparing hosting or data platforms, compare the full month at expected use: seats, downloads, storage, idle time, delay after sleeping and extras. An entry price proves little, and a working product rarely deserves a migration for that alone. Large files usually belong in object storage; a short-lived signed URL lets the browser upload directly without passing through the server.

## 5. Consent, rights and records

- Ask only for data the task needs, and say why beside any field that surprises.
- Load optional trackers after acceptance. Rejecting takes the same effort, boxes start empty, and marketing is separate from the terms. Keep what was accepted, which version and when.
- Offer export and deletion that reach every place the data lives, with a visible result. Decide what sign-up does after deletion.
- State automatic renewal, price and cancellation before payment, and disclose AI processing where people hand over data.
- Keep a list of providers that receive data. Rules for minors, transfers and breach notices depend on the country: get them reviewed.

## 6. Know when it breaks

Before inviting testers, record errors with the app version and the failed step, and record the main action so you can see where people stop. Mask personal data in logs and session replays, and ask for consent where required. Restore one backup to prove it works. Provide a way to report a problem from the screen where it happened.

## Report

List what was tested, on which account and build, the result, and what was not checked. Mark a predicted risk as a risk, not a finding. Never write "secure" or "compliant" from this list.
