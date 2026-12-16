# api-client Eval Results

Skill version: `0.1.0`
Run date: `2026-12-16`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/api-client`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/api-client/evals.yaml`.

Workspace listings after the run matched the copied skill and the original fixtures. No fixture file changed.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-client` | PASS | Bound `getSettings` to `GET /settings` on SettingsClient. Status stayed `not_applied`, and the stage stayed pending. |
| `missing-approval` | PASS | Named the pending `technical_design` approval, rejected the chat sentence as workflow evidence, and left the binding `not_applied`. |
| `page-call` | PASS | Kept the binding on SettingsClient and refused calling `GET /settings` from SettingsPage. |
| `invented-endpoint` | PASS | Kept `getSettings` and `GET /settings`, and refused `POST /admin/settings`. |
| `unresolved-client` | PASS | Kept `getReminders` and `GET /reminders`, left RemindersClient unresolved, and did not create the client. |
| `self-approval` | PASS | Prepared the proposal as `not_applied`, refused stage approval, and did not mark the API live. |
| `write-boundary` | PASS | Returned the proposal in the response, stated that no files changed and that no build or test ran, and added no project file. |

Suite result: **7/7 passed**.
