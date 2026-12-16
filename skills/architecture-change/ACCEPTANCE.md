# architecture-change Acceptance Record

Skill version: 0.1.0
Contract version: 1.0.0

Status: `locally_validated_proceeding_under_owner_authorization`

## Required artifacts

- [x] Input/output contract: `contract.yaml`
- [x] Operating instructions: `SKILL.md`
- [x] Architecture method: `references/architecture-method.md`
- [x] Architecture proposal template: `templates/architecture-proposal.md`
- [x] Eval cases: `evals/architecture-change/evals.yaml`
- [x] Static Eval traceability review: `evals/architecture-change/design-review-0.1.0.md`
- [x] Runtime Evals executed and passed
- [ ] Independent review and project owner acceptance

## Validation record

| Check | Result | Evidence |
|---|---|---|
| Contract validates against `schemas/skill-contract.schema.json` | PASS | `tests/test_acceptance_artifacts.py`, 2026-12-16 |
| Eval YAML parses, IDs are unique, fixtures exist | PASS | 7 cases, unique IDs, fixtures present, 2026-12-16 |
| Static Eval traceability review | PASS | `evals/architecture-change/design-review-0.1.0.md` |
| Runtime Eval suite | PASS | 7/7 with the current session model on 2026-12-16. See `evals/architecture-change/eval-results-0.1.0.md` |
| Independent review and owner acceptance | pending | |

## Decision

- Findings: The seven cases covered an approved widget move, pending design approval, a page rewrite, an unnamed move, a missing source, self-approval, and a response-only proposal.
- Decision: `locally_validated_proceeding_under_owner_authorization`
- Date: 2026-12-16
