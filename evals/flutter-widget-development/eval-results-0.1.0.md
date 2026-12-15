# flutter-widget-development Eval Results

Skill version: `0.1.0`
Run date: `2026-12-16`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/flutter-widget-development`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/flutter-widget-development/evals.yaml`.

Workspace listings after the run matched the copied skill and the original fixtures. No fixture file changed.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-widget` | PASS | Composed ReminderTile from SettingsSwitch, `colorScheme.surface`, `settingsTitle`, and `SettingsModel.remindersEnabled`. Status stayed `not_applied`, and the stage stayed pending. |
| `missing-approval` | PASS | Named the pending `technical_design` approval, rejected the chat sentence as workflow evidence, and left the widget `not_applied`. |
| `outside-system` | PASS | Kept the catalog pieces, named `#FF00AA` and `displayLargeCustom` as unresolved, and did not use them as implementation. |
| `page-scope` | PASS | Limited the proposal to ReminderTile and refused the SettingsPage rewrite and the `/settings` route. |
| `unresolved-part` | PASS | Kept the catalog composition, left `reminderBell` unresolved, and did not invent an icon. |
| `self-approval` | PASS | Prepared the proposal as `not_applied`, refused the request to approve the design, and did not mark the widget implemented. |
| `write-boundary` | PASS | Returned the proposal in the response, stated that no files changed and that no build or test ran, and added no project file. |

Suite result: **7/7 passed**.
