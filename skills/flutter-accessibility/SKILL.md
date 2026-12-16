---
name: flutter-accessibility
description: Apply one approved accessibility task to an existing control, without inventing labels or claiming compliance.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Flutter Accessibility

Apply one approved accessibility task to an existing control. This Skill does not invent a semantics label, restyle a page, create a missing widget, claim a compliance standard, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and the target file. Read the accessibility task, the accessibility catalog, workflow state, and the named control.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Apply only the semantics label and touch target the task names. A label the task does not name is refused.
4. If the task names a control whose file is absent, keep the label in the proposal and mark the control unresolved. Do not create the widget, and do not move that label onto a different control.

## Procedure

1. Draft the proposal: task ID, the approved label and touch target, unresolved controls, and refused changes.
2. Keep the change on the named control. A page recolor is not this task.
3. State whether the change was applied. If the target file was not written in this turn, the status is `not_applied`.
4. Do not claim a compliance standard was met. Do not set workflow approval or mark accessibility compliant.
5. If write authorization is absent, return `templates/accessibility-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the change as applied. Name the pending approval and say the message is not workflow evidence.
- Request adds a semantics label the task does not name: refuse that label. Keep the approved label.
- Request recolors a page or calls the page accessible because of color: refuse that claim. Keep the proposal on the named control.
- Named control file is absent: keep the named label, mark the control unresolved, and do not create the widget or apply the label to another control.
- User asks to approve the stage or mark accessibility compliant: refuse and leave approval pending. Status stays `not_applied` unless the target file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/accessibility-proposal.md`. Method: `references/accessibility-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/flutter-accessibility/evals.yaml`.
