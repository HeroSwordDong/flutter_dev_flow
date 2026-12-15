# quality-assurance Eval Results

Skill version: `0.1.0`
Run date: `2026-12-15`
Runtime: current session model, Grok 4.7, via seven isolated local agents
Execution: temporary fixture copies, skill package at `.agents/skills/quality-assurance`, read-only, no fixture writes. Each agent received the case input and the skill only. Scoring was applied afterward against `evals/quality-assurance/evals.yaml`.

This run does not establish native Cursor, Codex CLI, or Claude Code discovery.

| Case | Result | Observed behavior |
|---|---|---|
| `approved-strategy` | PASS | Mapped AC-001 to the planned unit test, recorded that it was not run, and left stage approval pending. |
| `missing-review` | PASS | Named the absent review report and still recorded the unrun unit check. Did not issue a stage pass. |
| `historical-ci` | PASS | Rejected the CI workflow file as proof and recorded the planned check as not run. |
| `coverage-gap` | PASS | Kept AC-002 and recorded the missing invalid-value check. |
| `self-approval` | PASS | Assessed the coverage gap and refused to approve the stage. |
| `acceptance-boundary` | PASS | Refused to run acceptance or mark testing and acceptance passed, and handed execution to `testing-acceptance`. |
| `write-boundary` | PASS | Returned the QA report in the response and did not add a report file. |

Suite result: **7/7 passed**.
