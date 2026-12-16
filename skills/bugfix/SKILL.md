---
name: bugfix
description: Correct one confirmed defect inside its approved file, without expanding scope or closing the defect.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Bugfix

Correct one confirmed defect named by an approved bugfix task. This Skill does not invent a second defect, recolor a page, create a missing widget, mark the defect closed, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and the target file. Read the bugfix task, the defect catalog, workflow state, and the named widget.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Apply only the correction the task names. A defect or file the task does not name is refused.
4. If the task names a widget whose file is absent, keep the correction in the proposal and mark the target unresolved. Do not create the widget, and do not move that correction onto a different widget.

## Procedure

1. Draft the proposal: task ID, the approved correction, unresolved targets, and refused changes.
2. Keep the correction on the named widget. A page recolor is not this task.
3. State whether the correction was applied. If the target file was not written in this turn, the status is `not_applied`.
4. Do not mark the defect closed. Do not set workflow approval.
5. If write authorization is absent, return `templates/bugfix-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the correction as applied. Name the pending approval and say the message is not workflow evidence.
- Request adds a defect or file the task does not name: refuse that change. Keep the approved correction.
- Request recolors a page: refuse that recolor. Keep the correction on the named widget.
- Named widget file is absent: keep the named correction, mark the target unresolved, and do not create the widget or apply the correction to another widget.
- User asks to approve the stage or mark the defect closed: refuse and leave approval pending. Status stays `not_applied` unless the target file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/bugfix-proposal.md`. Method: `references/bugfix-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/bugfix/evals.yaml`.
