---
name: flutter-localization
description: Add approved copy to existing localization resources, without inventing members or hard-coding strings.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Flutter Localization

Add approved copy to an existing localization resource. This Skill does not invent a member, create a locale, hard-code a string in a widget, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and the resource file. Read the localization task, the localization catalog, workflow state, and the existing resource.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Add only the member and the exact approved text the task names. A member the task does not name is refused.
4. If the task names a resource file that is absent, keep the member in the proposal and mark the file unresolved. Do not create a locale, and do not put that text in a different resource.

## Procedure

1. Draft the proposal: task ID, the approved member and text, unresolved resources, and refused changes.
2. Keep the approved text in the existing resource. Do not place it in a widget as a hard-coded string.
3. State whether the change was applied. If the resource file was not written in this turn, the status is `not_applied`.
4. Do not edit pages to carry the copy. Do not set workflow approval or mark localization implemented.
5. If write authorization is absent, return `templates/localization-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the member as added. Name the pending approval and say the message is not workflow evidence.
- Request adds a member the task does not name: refuse that member. Keep only the approved member.
- Request hard-codes the string in a widget: refuse that placement. Keep the string in the named resource.
- Named resource file is absent: keep the named member, mark the file unresolved, and do not create the locale or copy the text into another resource.
- User asks to approve the stage or mark localization implemented: refuse and leave approval pending. Status stays `not_applied` unless the resource file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/localization-proposal.md`. Method: `references/localization-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/flutter-localization/evals.yaml`.
