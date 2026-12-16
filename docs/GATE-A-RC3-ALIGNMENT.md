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

JSON Schema validates document structure. `validate_workflow.py` checks configured stage order, gate consistency, approval requirements, waiver restrictions and event ID uniqueness. A snapshot may omit stages that have not been recorded. `current_stage` must be a key in `stages`. A recorded stage requires each earlier stage to be present and `completed` or `waived`. `work_status` stays an optional free string in RC3 and is not checked against per-stage enums. Append-only enforcement, authorization, durable audit retention and cross-revision event uniqueness remain responsibilities of repository permissions or a controlled state service.

## 2026-12-16 consistency pass

The Gate A candidate prose was aligned to the existing schemas. The three schema files and three examples were not modified, so `schemas/` and `specs/` remain byte-identical to `FAES-Gate-A-1.0.0-rc3`. Skill contracts and runtime Eval records stay valid. RC3 is still a candidate. The compatible set is Gate A `1.0.0-rc3`, Gate B `0.6.0`, contract version `1.0.0`, and adapter config `0.1.0`. See the candidate file `07-FAES-版本兼容说明-1.0.0-rc3.md`. This note does not freeze Gate A and does not change the Gate B conclusion from `pending_external`.
