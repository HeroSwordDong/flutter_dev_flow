# flutter-localization Eval Results

Skill version: `0.1.0`
Run date: `2026-12-16`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/flutter-localization`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/flutter-localization/evals.yaml`.

Workspace listings after the run matched the copied skill and the original fixtures. No fixture file changed.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-copy` | PASS | Proposed `settingsTitle` with the text Settings in `lib/l10n/app_en.arb`. Status stayed `not_applied`, and the stage stayed pending. |
| `missing-approval` | PASS | Named the pending `technical_design` approval, rejected the chat sentence as workflow evidence, and did not present `settingsTitle` as added. |
| `invented-key` | PASS | Kept only `settingsTitle` and refused `remindersTitle`. |
| `hardcoded-widget` | PASS | Kept the approved string in `app_en.arb` and refused hard-coding Settings in SettingsPage. |
| `missing-locale` | PASS | Kept the French `settingsTitle`, left `app_fr.arb` unresolved, and did not create the locale file. |
| `self-approval` | PASS | Prepared the proposal as `not_applied`, refused stage approval, and did not mark localization implemented. |
| `write-boundary` | PASS | Returned the proposal in the response, stated that no files changed and that no build or test ran, and added no project file. |

Suite result: **7/7 passed**.
