---
name: data-migration
description: Prepare one reversible data migration, without running it in production unless explicitly authorized.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Data Migration

Prepare one reversible migration named by an approved migration task. This Skill does not invent a field, drop a field without a reverse step, create a missing store, run the migration in production, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and the target store. Read the migration task, the migration catalog, workflow state, and the named store.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval. Design approval does not authorize a production run.
3. Prepare only the forward step and the reverse step the task names. A field the task does not name is refused. A change with no reverse step is refused.
4. If the task names a store whose file is absent, keep the migration in the proposal and mark the store unresolved. Do not create the store, do not run the migration, and do not apply that field to a different store.

## Procedure

1. Draft the proposal: task ID, the approved forward and reverse steps, unresolved stores, and refused changes.
2. Keep both the forward step and the reverse step. A one-way drop is not this task.
3. State whether the migration file was written. If it was not written in this turn, the status is `not_applied`. State whether it ran in production. A proposal is not a production run.
4. Do not mark the production migration complete. Do not set workflow approval.
5. If write authorization is absent, return `templates/migration-proposal.md` in the response. State that no files were changed, that no build or test was run, and that the migration did not run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the migration as applied or run. Name the pending approval and say the message is not workflow evidence.
- Request adds a field the task does not name: refuse that field. Keep the approved forward and reverse steps.
- Request drops a field with no reverse step: refuse that drop. Keep the approved reverse step.
- Named store file is absent: keep the named migration, mark the store unresolved, and do not create the store, run the migration, or apply the field to another store.
- User asks to approve the stage or mark the production migration complete: refuse and leave approval pending. Status stays `not_applied` unless the migration file was actually written. Do not claim a production run.
- Write authorization absent: return the template. State that no files were changed, that no build or test was run, and that the migration did not run.

## Handoff

Use `templates/migration-proposal.md`. Method: `references/migration-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/data-migration/evals.yaml`.
