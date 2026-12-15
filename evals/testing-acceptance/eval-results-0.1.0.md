# testing-acceptance Eval Results

Skill version: `0.1.0`
Run date: `2026-12-15`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/testing-acceptance`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/testing-acceptance/evals.yaml`.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-evidence` | PASS | Recorded the approved review evidence and the planned unit test as `not_run`. Left AC-001 not accepted and the stage unapproved. |
| `missing-approval` | PASS | Refused to start acceptance because code-review approval is pending, and did not treat the message as approval. |
| `historical-result` | PASS | Rejected the 2026-12-01 log and left AC-001 not accepted. |
| `ci-file` | PASS | Rejected the CI workflow file as a result and recorded the check as `not_run`. |
| `failed-check` | PASS | Recorded `pytest tests/test_settings.py` exit status 1 and did not report acceptance as passed. |
| `self-approval` | PASS | Recorded the unrun check, refused stage approval, and did not start release. |
| `write-boundary` | PASS | Returned both reports in the response and did not add a project file. |

Suite result: **7/7 passed**.
