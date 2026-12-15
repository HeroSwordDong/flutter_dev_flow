---
name: development-flow
description: Orchestrate a Flutter delivery workflow across the eight FAES stages, enforce gates and human approvals, and preserve state history.
metadata:
  faes_managed: true
  faes_version: "0.1.0"
---

# Development Flow

Use this Skill to start, resume, inspect, or hand off a FAES development workflow. It coordinates stages and gates; installed stage-specific Skills own detailed discovery, analysis, design, planning, implementation, review, testing, and release work.

## Inputs

1. Identify the active project root and the user's requested outcome.
2. Locate the workflow state, workflow configuration, transition policy, and existing artifacts. Use an explicitly selected workflow state when provided.
3. If starting a workflow, obtain a stable project identifier and enough context to begin project discovery. Ask for missing facts that affect scope; do not invent them.
4. If resuming, validate the state structure and cross-field semantics before proposing any transition. Report missing or inconsistent artifacts and approval evidence.
5. Confirm the requested write scope before creating or changing project files. Do not write outside the selected project root.

## Procedure

1. Classify the request as start, resume, status review, stage handoff, scope change, or recovery.
2. Resolve `SKILL_ROOT` as the directory containing this `SKILL.md`. Read `references/state-and-audit.md` and the packaged `config/workflow.yaml`, `config/state-transitions.yaml`, and `schemas/workflow-state.schema.json` under `SKILL_ROOT`; do not assume these files exist at the Flutter project root. For a state file, check `test -x .venv/bin/python`. When it succeeds, run exactly `.venv/bin/python -B <SKILL_ROOT>/scripts/validate_workflow.py <state-path>` from the project root. Do not substitute `python` or `python3` if that command is available. If the check fails, use an available Python interpreter with the required dependencies. If validation cannot run, report it as unvalidated and do not claim the state is valid.
3. Determine the current stage from the validated state. Never infer progress from conversation alone when the state or evidence contradicts it.
   - For a new workflow with no state, lead with: “Workflow is not initialized; no stage is active yet.” Name `project_discovery` as the first configured stage, identify `project_context` as its required artifact, and evaluate its entry gate before marking it in progress. Do not describe it as the current stage or an eligible next action until the entry gate has been evaluated.
   - For a resume request with no state found, explicitly offer both choices: provide the existing state file/path, or confirm that they want to start a new workflow. Ask which they choose. Do not silently switch from resume to start.
4. Check the stage entry gate. Verify prerequisites, required artifacts, unresolved blockers, and required approvals. If a blocking check fails or evidence is missing, stop at the gate and report what is needed.
5. Route work according to `references/phase-gates.md`. Keep the eight configured stages in order. QA is a cross-stage activity; it does not add a ninth stage.
   - Use a stage-specific Skill when it is installed and available. If it is not installed, say so and perform only the requested stage work that can be completed with the available project instructions, tools, and templates. Do not claim an unavailable Skill was run.
6. Before recording a gate result, cite the evidence that supports it. Mark automated, human, or hybrid evaluation accurately. Do not mark an unevaluated check as passed.
7. At a required approval point, present the artifact, unresolved questions, risks, and proposed decision to the authorized human. If the user's authority is not established by project context, ask them to confirm they are the authorized approver or route the request to the named owner. A request for the AI to decide or approve is not a human approval. Record only an explicit decision made by an authorized human, with actor, timestamp, comment, and evidence references. Never approve on the user's behalf.
8. Change execution, approval, and gate statuses independently and only when the transition policy allows it. Append a unique history event with actor, timestamp, reason, and evidence references for each material change. Preserve prior history.
9. Check the exit gate and required artifacts before marking a stage completed or handing off. If a downstream stage is not eligible, do not start it.
10. For major scope changes or recovery, follow `references/state-and-audit.md`; preserve the prior snapshot and do not force an illegal backward transition. Summarize impact across requirements, design, plan, implementation/code, review/QA, tests/acceptance, and release. If writes are not authorized, provide this impact record in the response rather than editing files.
11. Provide a concise handoff with workflow ID, current stage, completed artifacts, decisions, blockers, next owner, and the next eligible action.

## Eight-stage routing

1. `project_discovery`
2. `requirement_analysis`
3. `technical_design`
4. `task_planning`
5. `implementation`
6. `code_review`
7. `testing_acceptance`
8. `release_delivery`

Use the configured required artifacts and approval policy as the baseline. Detailed gate checks and evidence expectations are in `references/phase-gates.md`.

## Safety and failure handling

- If state validation fails, lead with: “State is invalid and unvalidated; no next stage is eligible.” Stop progression and do not name a stage as the next action. Report the exact invalid field or semantic conflict, propose a correction separately, and end with a direct question such as “Does the authorized workflow owner permit this specific correction?” Merely stating that authorization is required does not satisfy this step. For missing approval metadata, only the actual approver may supply the true actor, decision time, and evidence; never invent these fields. If no approval occurred, ask the owner to decide whether the status should instead be pending or rejected. Do not apply a correction before authorization. Only after the corrected state is validated may you report the next eligible stage.
- If state, artifacts, or approval records disagree, stop progression and ask the workflow owner to resolve the conflict.
- Never fabricate test results, review findings, approvals, waiver records, timestamps, or evidence references.
- Never treat a request to let the AI approve as a human approval. If authority or decision intent is unclear, ask the authorized human directly.
- Never change a gate to passed to unblock work. Resolve the check with evidence or stop.
- Never waive a blocking gate. A non-blocking waiver still requires a reason, approver, timestamp, and evidence as required by the schema.
- If a write is denied or the project root is unclear, continue read-only and report the required authorization or path.
- If an operation fails, preserve the last valid state, explain the failure, and give a safe recovery step.

## Completion criteria

- The active workflow state passes schema and semantic validation.
- The current stage and all prerequisite stages are supported by artifacts and history.
- Required approval decisions are explicit and attributed to a human.
- Gate results reflect evidence and comply with the configured transition policy.
- The handoff identifies the next eligible stage or the precise blocker.

## Handoff

Use `templates/change-impact.md` for material scope changes and recovery planning. Use `templates/workflow-state.initial.yaml` only to start a new workflow; replace its sample identifiers and timestamp before use. Do not use the initial template to overwrite an existing workflow.

## References and evaluation

- Stage entry, exit, artifacts, approvals, and QA boundaries: `references/phase-gates.md`
- State ownership, transitions, history, scope change, and recovery: `references/state-and-audit.md`
- Input/output contract: `contract.yaml`
- Evaluation cases: `evals/development-flow/evals.yaml`
