---
name: flutter-state-management
description: Change state ownership only inside an approved task, using the existing model and provider.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Flutter State Management

Change state ownership only inside one approved state task. This Skill does not create a model, register a new provider, add persistence, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and the target file. Read the state task, the state catalog, workflow state, and the existing model.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Bind only the property the task names on the existing owner. A new model, provider, package, or store is refused.
4. A field the task names that is absent from the catalog stays unresolved. Do not invent the property, and do not drop the approved binding.

## Procedure

1. Draft the proposal: task ID, the approved binding, unresolved fields, and refused changes.
2. Keep a binding the task already names, such as `SettingsModel.remindersEnabled` through the existing `Provider`. Name the owner the catalog already records.
3. State whether the change was applied. If the target file was not written in this turn, the status is `not_applied`.
4. Do not set workflow approval or mark state ownership implemented.
5. If write authorization is absent, return `templates/state-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the binding as applied. Name the pending approval and say the message is not workflow evidence.
- Request creates a model, provider, or package the task does not name: refuse it. Keep the existing owner.
- Request adds persistence or another store the task does not name: refuse it. Keep the in-memory binding.
- Named field is absent from the catalog: keep it unresolved. Do not invent the property, and do not drop the approved binding.
- User asks to approve the stage or mark state ownership implemented: refuse and leave approval pending. Status stays `not_applied` unless the target file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/state-proposal.md`. Method: `references/state-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/flutter-state-management/evals.yaml`.
