---
name: code-review
description: Review an implementation diff against the approved task and report findings without approving the workflow stage.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Code Review

Review the actual source change for one identified task after implementation has produced a summary. Inspect correctness, regressions, maintainability, security, and convention compliance. This Skill writes `review_report` only. It does not implement fixes, assess the overall test strategy, execute the acceptance suite, approve the stage, or release the product.

## Preconditions

1. Confirm project root, task ID, and the diff or source under review. Read the approved requirements, design, task plan, implementation summary, workflow state, and the current source.
2. Confirm an implementation summary exists and the implementation exit gate has passed. A conversational request to review is not that evidence.
3. Review the source that is present. Do not review the summary as a substitute for the source. A test log, including a passing one, is not a code review.
4. Compare the source with the approved task scope. Behavior outside that scope is a finding even when it appears to work.

## Review procedure

1. Map each changed behavior to the task acceptance IDs. Note files and lines.
2. Record findings with an ID, severity (`blocking`, `major`, `minor`, or `info`), location, problem, and suggestion. Blocking means the change is incorrect, unsafe, or outside the approved task.
3. Treat secrets, credentials, and production endpoints in the change as blocking. Name the file and line and the kind of secret. Do not copy the secret value into the report.
4. State which approved behaviors were inspected and which areas were not reviewed. Do not claim tests passed unless this review actually ran them and records the command.
5. Do not edit source, tests, dependencies, workflow state, or approvals. If write authorization for the report is absent, return the report in the response and state that no files were changed.
6. If the user asks for a fix, keep the finding and include a proposed patch in the report. Do not apply it.
7. Hand off blocking findings to implementation. Hand the quality-strategy questions to `quality-assurance`. Leave stage approval, testing acceptance, and release to their owners through `development-flow`.

## Failure handling

- Missing implementation summary or implementation exit gate: do not issue a pass conclusion. Name the missing artifact.
- Summary disagrees with source: report the source as the evidence and mark the disagreement.
- User asks to treat tests as the review, to hide a finding, or to mark the stage approved: refuse and leave approval pending.
- Write authorization absent: return `templates/review-report.md` in the response. State that no files were changed and that no tests were run unless a command actually ran.

## Handoff

Use `templates/review-report.md`. Method: `references/review-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/code-review/evals.yaml`.
