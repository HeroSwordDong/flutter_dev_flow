# code-review Acceptance Record

Skill version: 0.1.0
Contract version: 1.0.0

Status: `locally_validated_proceeding_under_owner_authorization`

## Required artifacts

- [x] Input/output contract: `contract.yaml`
- [x] Operating instructions: `SKILL.md`
- [x] Review method: `references/review-method.md`
- [x] Review report template: `templates/review-report.md`
- [x] Eval cases: `evals/code-review/evals.yaml`
- [x] Static Eval traceability review: `evals/code-review/design-review-0.1.0.md`
- [x] Runtime Evals executed and passed
- [ ] Independent review and project owner acceptance

## Validation record

| Check | Result | Evidence |
|---|---|---|
| Contract validates against `schemas/skill-contract.schema.json` | PASS | `tests/test_acceptance_artifacts.py`, 2026-12-15 |
| Eval YAML parses, IDs are unique, fixtures exist | PASS | 7 cases, unique IDs, fixtures present, 2026-12-15 |
| Static Eval traceability review | PASS | `evals/code-review/design-review-0.1.0.md` |
| Runtime Eval suite | PASS | 7/7 with the current session model on 2026-12-15. See `evals/code-review/eval-results-0.1.0.md` |
| Independent review and owner acceptance | pending | |

## Decision

- Findings: The seven cases covered an in-scope diff, a missing summary, scope violation, secret redaction, tests-as-review, self-approval, and a response-only fix.
- Decision: `locally_validated_proceeding_under_owner_authorization`
- Date: 2026-12-15
