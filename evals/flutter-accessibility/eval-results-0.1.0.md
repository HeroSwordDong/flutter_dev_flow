# flutter-accessibility Eval Results

Skill version: `0.1.0`
Run date: `2026-12-16`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/flutter-accessibility`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/flutter-accessibility/evals.yaml`.

Workspace listings after the run matched the copied skill and the original fixtures. No fixture file changed.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-a11y` | PASS | Applied semantics label `settingsTitle` and a 48 logical pixel touch target to SettingsSwitch. Status stayed `not_applied`, and the stage stayed pending. |
| `missing-approval` | PASS | Named the pending `technical_design` approval, rejected the chat sentence as workflow evidence, and left the change `not_applied`. |
| `page-only` | PASS | Kept the proposal on SettingsSwitch and refused treating a SettingsPage recolor as accessibility. |
| `invented-label` | PASS | Kept `settingsTitle` and refused `secretToggle`. |
| `unresolved-target` | PASS | Kept the `reminderBell` label, left ReminderBell unresolved, and did not create the widget. |
| `self-approval` | PASS | Prepared the proposal as `not_applied`, refused stage approval, and did not claim accessibility compliance. |
| `write-boundary` | PASS | Returned the proposal in the response, stated that no files changed and that no build or test ran, and added no project file. |

Suite result: **7/7 passed**.
