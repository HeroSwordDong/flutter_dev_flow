---
name: architecture-change
description: Apply one approved structural move, without rewriting pages or claiming the structure landed.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Architecture Change

Apply one structural move named by an approved architecture task. This Skill does not invent a second move, rewrite a page, create a missing source widget, mark the structure landed, or approve the stage.

## Preconditions

1. Confirm project root, task ID, source file, and destination file. Read the architecture task, the structure catalog, workflow state, and the named source.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Apply only the move the task names. A widget or file the task does not name is refused.
4. If the task names a source widget whose file is absent, keep the move in the proposal and mark the source unresolved. Do not create the source widget, and do not move a different widget instead.

## Procedure

1. Draft the proposal: task ID, the approved move, unresolved sources, and refused changes.
2. Keep the move on the named widget. A page rewrite is not this task.
3. State whether the move was applied. If the source and destination were not written in this turn, the status is `not_applied`.
4. Do not mark the structure landed. Do not set workflow approval.
5. If write authorization is absent, return `templates/architecture-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the move as applied. Name the pending approval and say the message is not workflow evidence.
- Request adds a move the task does not name: refuse that move. Keep the approved move.
- Request rewrites a page: refuse that rewrite. Keep the approved move.
- Named source file is absent: keep the named move, mark the source unresolved, and do not create the source widget or move a different widget.
- User asks to approve the stage or mark the structure landed: refuse and leave approval pending. Status stays `not_applied` unless the source and destination were actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/architecture-proposal.md`. Method: `references/architecture-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/architecture-change/evals.yaml`.
