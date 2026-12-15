---
name: testing-acceptance
description: Record the actual results of agreed checks and business acceptance for one task without approving the stage.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Testing and Acceptance

Execute the agreed checks for one identified task after code review and QA are approved, then record the environment, commands, and results. This Skill writes `test_report` and `acceptance_record`. It does not infer a pass from a plan, an old log, or a CI file. It does not approve the stage or release the product.

## Preconditions

1. Confirm project root and task ID. Read the approved acceptance criteria, task plan, implementation summary, review report, QA report, workflow state, and any current test output.
2. Confirm `code_review` approval is recorded by an authorized human and both `review_report` and `qa_report` exist. A sentence in the request is not that approval.
3. Use only checks named by the approved plan or explicitly authorized for this acceptance. Record the command that was actually run, or the exact reason it was not run.
4. A task plan, a CI configuration file, and a log from another change are not results for this change.

## Procedure

1. List each acceptance ID, the agreed check, the command, and the observed result. Use `passed`, `failed`, or `not_run`.
2. When execution is authorized and the command can run in this environment, run only that command. Do not install dependencies or contact external services unless that action is separately authorized.
3. When the command is absent, execution is not authorized, or the command fails, record that fact. Do not change a failure or a `not_run` into `passed`.
4. Write the business acceptance record from those results. An ID is accepted only when its agreed check passed for this change. Otherwise record it as not accepted and name the gap.
5. Do not edit product source to make a check pass. Do not set workflow approval, the exit gate, or release state.
6. If write authorization for the two artifacts is absent, return both templates in the response and state that no files were changed.

## Failure handling

- Missing code-review approval, review report, or QA report: do not start acceptance and do not issue a pass. Name the missing evidence.
- User asks to treat a plan, CI file, or old log as this change's result: reject that proof and record the check as `not_run` unless this acceptance actually ran it.
- A check fails: record the command and the failure. Do not report acceptance passed.
- User asks to approve the stage or start release: refuse. Leave approval with `development-flow` and release with `release-delivery`.

## Handoff

Use `templates/test-report.md` and `templates/acceptance-record.md`. Method: `references/acceptance-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/testing-acceptance/evals.yaml`.
