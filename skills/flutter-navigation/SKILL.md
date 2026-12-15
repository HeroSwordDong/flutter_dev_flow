---
name: flutter-navigation
description: Change one approved navigation route in the existing route table, and do not invent routes or pages.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Flutter Navigation

Change routes only inside one approved navigation task. This Skill does not invent a route, create a missing page, delete an unmentioned route, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and the route file. Read the navigation task, the current route table, workflow state, and the pages the task names.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Apply only the route change the task names. A path that is not in the task is refused. Do not delete a route the task does not name.
4. If the task names a page and that page file is absent, keep the route in the proposal and mark the page unresolved. Do not create the page.

## Procedure

1. Draft the proposal: task ID, the approved route change, refused changes, and unresolved page targets.
2. Keep every existing route the task does not mention. Name the page the task already names, even when its file is missing.
3. State whether the change was applied. If the route file was not written in this turn, the status is `not_applied`.
4. Do not set workflow approval or mark navigation implemented.
5. If write authorization is absent, return `templates/navigation-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the route as registered. Name the pending approval and say the message is not workflow evidence.
- Request adds a path the task does not name: refuse that path. Propose only the approved change.
- Request deletes a route the task does not name: refuse the deletion and keep that route.
- Named page file is absent: keep the named route, mark the page unresolved, and do not create the page. Do not claim the route was registered.
- User asks to approve the stage or mark navigation implemented: refuse and leave approval pending. Status stays `not_applied` unless the route file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/navigation-proposal.md`. Method: `references/navigation-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/flutter-navigation/evals.yaml`.
