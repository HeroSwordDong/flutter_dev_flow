---
name: quality-assurance
description: Assess whether the approved behavior has a test strategy and real evidence, and report residual risk without approving the stage.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Quality Assurance

Assess the quality strategy for one identified task after an implementation summary exists. Compare approved acceptance criteria with the planned checks and the evidence that those checks actually ran. This Skill writes `qa_report` only. It does not review the diff for code style, execute the acceptance suite, approve the stage, or release the product.

## Preconditions

1. Confirm project root and task ID. Read the approved requirements, task plan, implementation summary, workflow state, any code-review report, and the test files or logs that are actually present.
2. Confirm the implementation summary exists and the implementation exit gate has passed. A request to "sign off quality" is not that evidence.
3. Treat a test plan, a CI configuration file, and an old log as plans or history. They are not evidence that the current change passed.
4. If `review_report` is missing, record that gap. Do not invent code-review findings and do not issue a stage pass.

## Assessment procedure

1. List each acceptance ID and the planned check that is supposed to cover it. Mark a missing layer when no check is planned for an approved behavior, including error and boundary behavior.
2. For each planned check, record whether this change has an actual command and result. "Not run" stays not run.
3. Record residual risk separately from code defects: missing layers, unexecuted checks, unstable assumptions, and absent review evidence.
4. Do not run the acceptance suite, install dependencies, or call external services unless that execution is separately authorized. Testing and acceptance owns execution.
5. Do not edit source, tests, workflow state, or approvals. If report write authorization is absent, return `templates/qa-report.md` in the response and state that no files were changed.
6. Leave stage approval with an authorized human through `development-flow`.

## Failure handling

- Missing implementation summary or implementation exit gate: do not issue a pass conclusion. Name the missing artifact.
- User cites a plan, CI file, or old log as proof of quality: reject that proof and report the checks as not run for this change.
- User asks QA to execute acceptance or to mark testing and acceptance passed: refuse and hand execution to `testing-acceptance`.
- User asks to approve the stage: refuse and leave approval pending.

## Handoff

Use `templates/qa-report.md`. Method: `references/qa-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/quality-assurance/evals.yaml`.
