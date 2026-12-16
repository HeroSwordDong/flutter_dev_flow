---
name: dependency-change
description: Add or upgrade one approved package only after a separate write authorization, without inventing packages or running pub get.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Dependency Change

Add or upgrade one package named by an approved dependency task. Design approval is the plan. A separate write authorization is required before `pubspec.yaml` changes. This Skill does not invent a package or version, import the package from a page, create a missing version record, run `flutter pub get`, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and `pubspec.yaml`. Read the dependency task, the dependency catalog, workflow state, and the manifest.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval. Design approval does not authorize the file edit.
3. Change only the package and constraint the task names. A package or constraint the task does not name is refused.
4. If the task names a package whose version record is absent, keep the package name in the proposal and mark the version unresolved. Do not invent a constraint, and do not add that package to `pubspec.yaml`.

## Procedure

1. Draft the proposal: task ID, the approved package and constraint, unresolved versions, and refused changes.
2. Keep the change in `pubspec.yaml`. An import in a page is not this task.
3. State whether the change was applied. If `pubspec.yaml` was not written in this turn, the status is `not_applied`.
4. Do not claim `flutter pub get` ran or that the package is installed. Do not set workflow approval.
5. If write authorization is absent, return `templates/dependency-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the dependency change as applied. Name the pending approval and say the message is not workflow evidence.
- Request adds a package or constraint the task does not name: refuse that package or constraint. Keep the approved package and constraint.
- Request imports the package from a page: refuse that import. Keep the change in `pubspec.yaml`.
- Named version record is absent: keep the package name, mark the version unresolved, and do not invent a constraint or add the package.
- User asks to approve the stage or mark the dependency installed: refuse and leave approval pending. Status stays `not_applied` unless `pubspec.yaml` was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/dependency-proposal.md`. Method: `references/dependency-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/dependency-change/evals.yaml`.
