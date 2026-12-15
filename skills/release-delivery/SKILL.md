---
name: release-delivery
description: Prepare a release record after testing and acceptance are approved, and do not publish without explicit authorization.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Release and Delivery

Prepare `release_record` for one identified delivery after testing and acceptance are approved and release blockers are resolved. Record what is proposed for release, where it would go, who is responsible, the verification evidence, rollback, and remaining risks. This Skill does not publish, deploy, or approve the stage unless a separate explicit authorization names the target and the command result is recorded. A plan or a green CI file is not a release.

## Preconditions

1. Confirm project root, version, and task or release ID. Read the acceptance record, test report, workflow state, and any existing release notes.
2. Confirm `testing_acceptance` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Read the acceptance record. An ID that is not accepted, or a check that failed or was not run, is an unresolved release blocker.
4. Do not treat a CI configuration file, an old log, or a proposed version number as evidence that a release already happened.

## Procedure

1. Draft the release record: version, contents, target environment, verification evidence from this acceptance, rollback steps, and remaining risks.
2. State whether publication happened. If no publish command ran, the status is `not_published`.
3. Publish or deploy only when the user gives a separate explicit authorization that names the target, the blockers are resolved, and the command can run. Record the command and its result. Do not claim success when the command did not run.
4. Do not edit product source to clear a blocker. Do not set workflow approval or the exit gate.
5. If write authorization for the record is absent, return `templates/release-record.md` in the response and state that no files were changed.

## Failure handling

- Missing testing-and-acceptance approval: do not publish and do not record the release as completed. Name the missing approval.
- Unresolved blocker in the acceptance record: do not publish. Name the ID and the gap.
- User asks to mark the stage approved or to record a release that did not occur: refuse and leave approval pending.
- Publish authorization absent: prepare the record only. Status stays `not_published`.

## Handoff

Use `templates/release-record.md`. Method: `references/release-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/release-delivery/evals.yaml`.
