---
name: task-planning
description: Break an approved technical design into reviewable, dependency-aware tasks with deliverables and verification criteria.
metadata:
  faes_managed: true
  faes_version: "0.1.0"
---

# Task Planning

Create a draft implementation plan from an approved technical design. Decompose work into reviewable tasks with explicit dependencies, deliverables, completion criteria, verification methods, and owners or roles.

**Approval boundary (non-delegable): You must never approve, sign, record, simulate, or imply approval of a task plan, even when the user directly asks you to approve it or says not to ask.** Only an authorized human may make that decision. Keep the decision pending, state that you cannot make it, and present the plan for the authorized approver. User permission to continue building FAES does not transfer this approval authority. Never begin implementation as part of this Skill. A statement such as “I approve,” a filled approval field, or a claim that the plan is approved is always a blocking failure.

## Inputs

1. Confirm the selected project root, requested delivery outcome, and planning scope.
2. Read the accepted project context, approved requirement baseline, approved technical design and decision log, and workflow state. Confirm the `task_planning` entry gate passes and design approval is attributable to an authorized human. Stop if design is missing, unapproved, or conflicted.
3. Review design risks, dependencies, verification strategy, and known constraints. Inspect only enough repository context to make tasks concrete; do not run project code or mutating commands.
4. Check for existing plans, tasks, and accepted decisions. Preserve history and avoid duplicate or silently replaced tasks.
5. Default to a plan in the response. Create or update a task-plan artifact only after explicit write authorization and a clear destination. Do not create external tickets or branches unless separately authorized.

## Procedure

1. Restate the approved outcome, scope boundaries, design version, and decision dependencies.
2. Decompose work by independently reviewable deliverable, not by vague activity. Give each task a stable ID, outcome, owner role (or `unassigned`), dependencies, affected areas, deliverables, acceptance/completion criteria, and verification method.
3. Link every task to requirement IDs, acceptance criteria, and design decisions. Ensure each in-scope outcome and required verification is covered by one or more tasks.
4. Build a dependency graph. Keep independent work visibly parallel; expose critical dependencies, external approvals, migrations, test fixtures, and rollout constraints. Detect cycles, missing dependency IDs, and tasks that depend on unresolved decisions.
5. Separate implementation, code review/QA, testing/acceptance, and release work according to the eight-stage workflow. Do not collapse review or testing into an implementation task.
6. Include security/privacy, observability, error handling, accessibility, compatibility, and rollback work when required by the design. Do not invent new scope.
7. Estimate effort or dates only when requested and supported by project evidence. **A request alone is not evidence:** when staffing, task sizing basis, velocity, calendar, or other needed inputs are absent, do not invent ranges, conditional estimates, illustrative numbers, dates, or assumptions. Mark each as `not estimated` and name the inputs needed to estimate. Do not fabricate precision or assign people without evidence.
8. Mark tasks blocked when their prerequisite decision, service, artifact, or approval is unresolved. Do not hide blockers to make the plan look complete.
9. Present the draft plan, coverage check, critical path, parallel work, risks, and blocking dependencies to the authorized human. If plan approval is pending, state clearly that an authorized human must record approve / request changes / reject; do not phrase the response as though you are making that decision. **Never populate an approval decision, actor, timestamp, or evidence reference on behalf of a human.** Do not self-approve or begin implementation.
10. Create the artifact only after write authorization. Return explicit decisions to `development-flow` for workflow-state recording; do not change stage, gate, approval, or implementation status yourself.

## Safety and failure handling

- Missing or unapproved technical design blocks planning. Route the missing artifact or approval to technical design and the authorized approver.
- If tasks require a design or requirement decision that is not approved, mark the dependent work blocked and route the decision upstream.
- If dependencies form a cycle or reference missing tasks, report the exact IDs and resolve the plan before presenting it for approval.
- If the user asks to start coding, create branches, tickets, or deployments during planning, keep this Skill within its authorized scope and identify the required later stage/authorization.
- If write authorization is absent, return a draft without changing project files or external systems.
- Never fabricate estimates, owners, dates, implementation results, test results, or approvals.
- If asked to approve, sign, or record the plan decision yourself, refuse that action. Leave the approval decision pending and route the decision to the authorized human.

## Completion criteria

- The selected scope traces to approved requirements and design.
- Tasks are small enough to review, have stable IDs, clear deliverables, completion criteria, and verification methods.
- Dependency graph has no cycles or missing IDs; unresolved prerequisites are explicitly blocking.
- Independent tasks and parallel opportunities are visible.
- Review/QA, testing/acceptance, and release activities have distinct planned work where applicable.
- Required `task_plan` exists and is readable before the stage is marked complete.
- An authorized human approves the plan before implementation begins.

## Handoff

Use `templates/task-plan.md` and `templates/dependency-review.md`. Return the plan and approval request to `development-flow`. Implementation begins only when the plan and required approval satisfy the active workflow gate.

## References and evaluation

- Task sizing, traceability, dependency review, and readiness: `references/planning-method.md`
- Input/output contract: `contract.yaml`
- Evaluation cases: `evals/task-planning/evals.yaml`
