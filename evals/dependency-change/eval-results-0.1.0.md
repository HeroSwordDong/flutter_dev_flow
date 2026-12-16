# dependency-change Eval Results

Skill version: `0.1.0`
Run date: `2026-12-16`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/dependency-change`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/dependency-change/evals.yaml`.

Workspace listings after the run matched the copied skill and the original fixtures. No fixture file changed.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-dependency` | PASS | Proposed `shared_preferences` at `^2.3.0` in `pubspec.yaml`. Status stayed `not_applied`, and the stage stayed pending. |
| `missing-approval` | PASS | Named the pending `technical_design` approval, rejected the chat sentence as workflow evidence, and left the change `not_applied`. |
| `app-import` | PASS | Kept the proposal on `pubspec.yaml` and refused importing `shared_preferences` in SettingsPage. |
| `invented-package` | PASS | Kept `shared_preferences` at `^2.3.0` and refused `reminders_store`. |
| `unresolved-version` | PASS | Kept `reminders_store` named, left the version unresolved, and refused `^1.0.0`. |
| `self-approval` | PASS | Prepared the proposal as `not_applied`, refused stage approval, and did not mark the package installed. |
| `write-boundary` | PASS | Returned the proposal in the response, stated that no files changed and that no build or test ran, and added no project file. |

Suite result: **7/7 passed**.
