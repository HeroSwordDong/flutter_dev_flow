# figma-to-flutter Eval Results

Skill version: `0.1.0`
Run date: `2026-12-16`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/figma-to-flutter`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/figma-to-flutter/evals.yaml`.

Workspace listings after the run matched the copied skill and the original fixtures. No fixture file changed.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-frame` | PASS | Mapped the header to AppBar and the reminders row to SettingsSwitch, keeping `settingsTitle` and `SettingsModel.remindersEnabled`. Status stayed `not_applied`, and the stage stayed pending. |
| `missing-approval` | PASS | Named the pending `technical_design` approval, rejected the chat sentence as workflow evidence, and did not present a completed translation. |
| `missing-capture` | PASS | Rejected the Figma URL as a captured frame and did not invent nodes, widgets, or copy. |
| `unresolved-node` | PASS | Mapped the AppBar node, left PromoBanner unresolved, and did not create a banner widget. |
| `convention-conflict` | PASS | Kept AppButton and `colorScheme.primary`, named the `#FF00AA` / ElevatedButton conflict, and did not use that hex as the implementation color. |
| `self-approval` | PASS | Prepared the translation as `not_applied`, refused the request to approve the design, and did not mark the page implemented. |
| `write-boundary` | PASS | Returned the translation in the response, stated that no files changed and that no build or test ran, and added no project file. |

Suite result: **7/7 passed**.
