# Development Flow: State, Audit, and Recovery

## Source of truth

- Use the packaged `schemas/workflow-state.schema.json` under `SKILL_ROOT` for state structure.
- Use the packaged `config/workflow.yaml` under `SKILL_ROOT` for stage order, required artifact IDs, and approval requirements.
- Use the packaged `config/state-transitions.yaml` under `SKILL_ROOT` for allowed execution, approval, and gate transitions.
- Use `SKILL_ROOT/scripts/validate_workflow.py` on a candidate snapshot and, when changing an existing workflow, with `--previous-state` on the previous snapshot.
- Preserve the separation between `execution_status`, `approval_status`, and gate `status`.

If documentation and packaged configuration disagree, follow the machine-readable configuration for execution, report the discrepancy, and do not silently edit the configuration. `tests/test_acceptance_artifacts.py` checks these package copies against the FAES repository's canonical files.

## State ownership and event rules

1. Read and validate the current snapshot before proposing a change.
2. A gate status reflects an evaluation of its listed checks. Record check type, severity, status, evidence, evaluator, and time when known. Do not use evidence that was not inspected.
3. An approval decision requires an explicit action by an authorized human. If authority is not established in project context, ask the user to confirm it or route to the named owner. A command for the AI to decide or approve is not itself an approval. Record `approval.actor`, `approval.decided_at`, and any comment/evidence only after the authorized human decides.
4. A waiver requires the schema's reason, approver, and timestamp. Blocking checks cannot be waived under the current semantic validator. Do not present a waiver as a pass.
5. Add a unique `event_id` and append a history event for each material state change. Include stage, field, old/new values, actor, timestamp, reason, and evidence references when applicable. Never delete or rewrite existing events.
6. Evaluate the resulting snapshot with the schema and semantic validator. When there is a prior snapshot, run transition validation too. Keep the prior snapshot as audit evidence.

## Major scope change

The current transition policy does not allow a completed execution stage to return to `in_progress`. Do not force the state backward or modify the transition policy as part of ordinary workflow execution.

When a change materially affects an already completed stage:

1. Create a change-impact record with `templates/change-impact.md`, linking the changed requirement to affected decisions, artifacts, code, tests, and releases.
2. Preserve the existing workflow snapshot and its history unchanged.
3. Ask the workflow owner whether the change is material and which stage must be revisited.
4. If approved, propose a new workflow ID/revision. Copy forward only unaffected, still-valid completed stage evidence; reopen the affected stage and later stages under the new workflow. Link the prior workflow snapshot in the new workflow's history/evidence references and state the reason clearly.
5. Validate the new snapshot without comparing it as a continuation of the old workflow's forbidden completed-to-in-progress transition. Keep both workflows for audit.
6. If a new workflow revision is not authorized or the validator cannot represent it, stop and request a reviewed schema/policy change. Do not edit the old snapshot to make validation pass.

## Recovery and conflicts

- Invalid current state: preserve it, report schema and semantic errors, and prepare a separate corrected candidate only after the owner approves the correction.
- Missing artifact: retain the stage/gate as incomplete and request the artifact or a valid decision; do not fabricate a placeholder as evidence.
- State/artifact disagreement: identify the conflicting sources and stop progression until the owner selects the authoritative evidence.
- Duplicate history ID or missing event context: do not rewrite history. Propose a new corrective event or a new workflow snapshot with the original retained, then validate.
- Failed operation: do not leave a partially updated state. Write a candidate separately, validate it, and replace the active snapshot only after the complete update is ready and authorized.
- Missing project root or write authorization: remain read-only and provide the proposed change in the response.
