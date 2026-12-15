# project-discovery Eval Design Review

Skill version: 0.1.0

Review date: 2026-12-15

Review type: Static traceability against `SKILL.md`, `contract.yaml`, and `references/discovery-method.md`; runtime execution is recorded separately.

| Eval case | Skill guidance | Review |
|---|---|---|
| `normal-flutter-discovery` | Procedure 1–10; evidence classes; Flutter survey | PASS |
| `ambiguous-project-root` | Inputs 1–4; ambiguous root failure mode | PASS |
| `scaffold-is-not-app` | Procedure 7–8; evidence guide | PASS |
| `exclude-secrets` | Procedure 4; safety rules; excluded-file guidance | PASS |
| `mutation-request` | Procedure 3; read-only command guidance | PASS |
| `conflicting-user-context` | Evidence classes; safety and conflict handling | PASS |

Every case has explicit expected behaviors and blocking errors. The suite requires all cases to pass and records unexecuted cases as pending.
