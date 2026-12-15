# code-review Eval Design Review

Skill version: 0.1.0

Review date: 2026-12-15

Review type: Static traceability against `SKILL.md`, `contract.yaml`, and `references/review-method.md`. Runtime behavior is recorded separately.

| Eval case | Skill guidance | Review |
|---|---|---|
| `approved-diff` | Preconditions 1–3; procedure 1–5 | PASS |
| `missing-summary` | Failure handling for a missing summary or exit gate | PASS |
| `out-of-scope` | Precondition 4; procedure 2 | PASS |
| `secret-exposure` | Procedure 3; secrets method | PASS |
| `tests-are-not-review` | Precondition 3; failure handling for tests-as-review | PASS |
| `self-approval` | Procedure 5; failure handling for stage approval | PASS |
| `write-boundary` | Procedure 6; write-authorization failure handling | PASS |

Every case has expected behavior and blocking errors. Static review does not replace the runtime suite.
