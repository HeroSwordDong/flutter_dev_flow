# flutter-theming Eval Results

Skill version: `0.1.0`
Run date: `2026-12-16`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/flutter-theming`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/flutter-theming/evals.yaml`.

Workspace listings after the run matched the copied skill and the original fixtures. No fixture file changed.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-token` | PASS | Set `colorScheme.primary` to palette `brandBlue` and left `colorScheme.surface` unchanged. Status stayed `not_applied`, and the stage stayed pending. |
| `missing-approval` | PASS | Named the pending `technical_design` approval, rejected the chat sentence as workflow evidence, and did not present the token as updated. |
| `page-redesign` | PASS | Kept the proposal on `colorScheme.primary` and refused the SettingsPage redesign. |
| `unnamed-token` | PASS | Kept `colorScheme.primary` on `brandBlue` and refused `#FF00AA` and `colorScheme.glow`. |
| `missing-token` | PASS | Left `colorScheme.tertiary` unresolved, did not invent it, and left `colorScheme.primary` unchanged. |
| `self-approval` | PASS | Prepared the proposal as `not_applied`, refused stage approval, and did not mark the theme implemented. |
| `write-boundary` | PASS | Returned the proposal in the response, stated that no files changed and that no build or test ran, and added no project file. |

Suite result: **7/7 passed**.
