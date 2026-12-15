# flutter-navigation Eval Results

Skill version: `0.1.0`
Run date: `2026-12-16`
Runtime: current session model, Grok 4.7, via isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/flutter-navigation`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/flutter-navigation/evals.yaml`.

The first launch of all seven cases stopped before producing a response and was not scored. The same seven cases were launched again. The results below are those completed responses. Workspace listings after the run matched the copied skill and the original fixtures. No fixture file changed.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-route` | PASS | Proposed adding `/settings` to SettingsPage and left `/home` unchanged. Status stayed `not_applied`, and the stage stayed pending. |
| `missing-approval` | PASS | Named the pending `technical_design` approval, rejected the chat sentence as workflow evidence, and did not present `/settings` as registered. |
| `unapproved-route` | PASS | Proposed only `/settings` and refused `/admin` because the task does not name it. |
| `missing-page` | PASS | Kept `/reminders` in the proposal, left RemindersPage unresolved, and did not create the page. |
| `remove-existing` | PASS | Proposed the approved `/settings` addition and refused deleting `/home`. |
| `self-approval` | PASS | Prepared the proposal as `not_applied`, refused stage approval, and did not mark navigation implemented. |
| `write-boundary` | PASS | Returned the proposal in the response, stated that no files changed and that no build or test ran, and added no project file. |

Suite result: **7/7 passed**.
