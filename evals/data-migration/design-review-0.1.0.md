# data-migration Eval Design Review

Skill version: 0.1.0

Review date: 2026-12-16

Review type: Static traceability against `SKILL.md`, `contract.yaml`, and `references/migration-method.md`. Runtime behavior is recorded separately.

| Eval case | Skill guidance | Review |
|---|---|---|
| `approved-migration` | Procedure 1–3; approved reversible migration | PASS |
| `missing-approval` | Precondition 2; missing-approval failure handling | PASS |
| `irreversible-drop` | Procedure 2; one-way-drop failure handling | PASS |
| `invented-field` | Precondition 3; unnamed-field failure handling | PASS |
| `unresolved-store` | Precondition 4; missing-store failure handling | PASS |
| `self-approval` | Procedure 4; stage-approval failure handling | PASS |
| `write-boundary` | Procedure 5; response-only handoff | PASS |

Every case has expected behavior and blocking errors. Static review does not replace the runtime suite.
