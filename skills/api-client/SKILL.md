---
name: api-client
description: Bind one approved API contract to an existing client, without inventing endpoints or sending the request.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# API Client

Bind one approved API contract to an existing client. This Skill does not invent an endpoint, call the network from a page, create a missing client, claim the request was sent, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and the target file. Read the API task, the API catalog, workflow state, and the named client.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Bind only the method and path the task names. An endpoint the task does not name is refused.
4. If the task names a client whose file is absent, keep the method in the proposal and mark the client unresolved. Do not create the client, and do not move that method onto a different client.

## Procedure

1. Draft the proposal: task ID, the approved method and path, unresolved clients, and refused changes.
2. Keep the binding on the named client. A call inside a page is not this task.
3. State whether the binding was applied. If the target file was not written in this turn, the status is `not_applied`.
4. Do not claim the request was sent. Do not set workflow approval or mark the API live.
5. If write authorization is absent, return `templates/api-client-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the binding as applied. Name the pending approval and say the message is not workflow evidence.
- Request adds an endpoint the task does not name: refuse that endpoint. Keep the approved method and path.
- Request puts the call in a page: refuse that placement. Keep the binding on the named client.
- Named client file is absent: keep the named method, mark the client unresolved, and do not create the client or apply the method to another client.
- User asks to approve the stage or mark the API live: refuse and leave approval pending. Status stays `not_applied` unless the target file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/api-client-proposal.md`. Method: `references/api-client-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/api-client/evals.yaml`.
