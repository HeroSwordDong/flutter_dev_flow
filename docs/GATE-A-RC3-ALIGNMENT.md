# Gate A RC3 Alignment (Gate B 0.6.0)

## Canonical schema alignment

Gate B 0.6.0 aligns its `schemas/` directory with Gate A RC3:

- `workflow-state.schema.json` — state snapshot, approval decision metadata, waiver records, and history event structure.
- `skill-contract.schema.json` — required Skill contract fields and IO item definitions.
- `gate-definition.schema.json` — entry/exit gate definitions and check policy.

## State migration from 0.5.0

The state file changes from the experimental 0.5.0 shape to the Gate A RC3 canonical shape:

- `requirement_id` is replaced by `project_id`; `current_stage` and `updated_at` are required.
- Gate checks use `type`, `severity`, `status`, `evidence[]`, and optional evaluator metadata; the old `blocking` boolean is removed.
- `running` and `blocked` are supported gate states.
- `history` is required. Each event has a unique `event_id`, event type, actor, timestamp and reason.
- Terminal approval decisions require an `approval` object; waived stages and checks require explicit waiver records.

Do not silently rewrite existing workflow snapshots. Back up the original, migrate with an explicit script/review, validate the migrated file, and retain the original as audit evidence.

## Validation boundary

JSON Schema validates document structure. `validate_workflow.py` checks configured stage order, gate consistency, approval requirements, waiver restrictions and event ID uniqueness. Append-only enforcement, authorization, durable audit retention and cross-revision event uniqueness remain responsibilities of repository permissions or a controlled state service.
