# dependency-change Eval Design Review

Skill version: 0.1.0

Review date: 2026-12-16

Review type: Static traceability against `SKILL.md`, `contract.yaml`, and `references/dependency-method.md`. Runtime behavior is recorded separately.

| Eval case | Skill guidance | Review |
|---|---|---|
| `approved-dependency` | Procedure 1–3; approved package change | PASS |
| `missing-approval` | Precondition 2; missing-approval failure handling | PASS |
| `app-import` | Procedure 2; page-import failure handling | PASS |
| `invented-package` | Precondition 3; unnamed-package failure handling | PASS |
| `unresolved-version` | Precondition 4; missing-version failure handling | PASS |
| `self-approval` | Procedure 4; stage-approval failure handling | PASS |
| `write-boundary` | Procedure 5; response-only handoff | PASS |

Every case has expected behavior and blocking errors. Static review does not replace the runtime suite.
