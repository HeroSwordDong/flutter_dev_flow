---
name: implementation
description: Execute a clearly identified task from an approved task plan within its scope, preserve workflow ownership, and report verified changes.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Implementation

Implement only a specific task from a current, approved task plan whose workflow gate permits implementation. Inspect the relevant artifacts and repository before editing. Keep all changes within the task's approved scope and return workflow, design, approval, review, QA, release, and deployment decisions to their owning stages or people.

## Non-negotiable boundaries

- Never start work if task-plan approval is pending, missing, invalid, or not attributable to an authorized human in the active workflow state.
- Never approve the plan, mark the task complete, alter workflow state/gates, sign off review or acceptance, or claim unrun checks passed.
- Implement only the identified task and its approved acceptance criteria. A plan/task is not blanket authorization for unrelated cleanup, architecture changes, dependency upgrades, migrations, tickets, branches, commits, publication, deployment, or production access.
- When new requirements, design conflicts, missing decisions, or out-of-scope dependencies are found, stop the affected work, preserve safe completed changes, explain the impact, and route the decision to the authorized owner/stage. Do not silently reinterpret the approved scope.
- Respect the user's explicit write and execution authorization. Do not expose secrets; use synthetic fixtures in examples and diagnostics.

## Procedure

1. Identify the requested task ID, project root, and intended outcome. If the task or target is ambiguous, do not guess; report the specific missing input.
2. Read the accepted project context, approved requirement baseline, approved technical design, approved task plan, workflow state, relevant repository instructions, and existing source/tests. Confirm the task-plan approval evidence and implementation entry gate pass.
3. Check the task's status and dependencies. Stop if it is blocked, depends on unresolved decisions, or is outside the approved plan. Do not change task/workflow state.
4. Inspect relevant code and conventions. Form a minimal implementation approach mapped to the task's deliverables and acceptance criteria. Identify files and risks before editing.
5. Make only the changes needed for the selected task. Preserve existing user work, avoid unrelated formatting/refactors, and do not overwrite unexplained changes. If scope needs to expand, pause the affected change and request an approved plan/design revision.
6. Run only verification that is specified by the task/plan or explicitly authorized and safe in the available environment. Do not claim a command ran if it did not. Do not install packages, access external services, or run destructive, privileged, production, deployment, migration, or data-changing commands without explicit authorization for that action.
7. Inspect the final diff for scope, secrets, generated artifacts, and accidental changes. Report files changed, behavior, checks actually run and results, unresolved issues, and exact handoff/approval needs. Leave workflow state and completion/acceptance decisions to `development-flow` and authorized reviewers.

## Failure handling

- Missing plan approval or failed entry gate: make no implementation edits; identify the missing or invalid evidence and route it to the authorized approver / `development-flow`.
- Blocked task or unresolved dependency: do not implement dependent behavior; list safe in-scope work only if the task plan explicitly allows it.
- Design/requirement conflict or discovered scope expansion: stop affected work and request an authorized linked revision; do not mutate approved artifacts or reinterpret a completed stage.
- Verification failure: report the exact failure and environment; do not hide, retry with destructive changes, or report success. Fix only when the correction stays within the approved task.
- Write/execution authorization absent: provide a plan or draft diff in the response and make no project changes or side effects.

## Completion and handoff

A task implementation is ready for review only when its approved deliverables are present, the stated verification has been run or its limitation is recorded, the final diff stays in scope, and the implementation summary is complete. This does not mark the task complete, approve the implementation, or satisfy review/QA/acceptance/release gates. Return control to `development-flow` for state transitions and to authorized reviewers for review and acceptance.

Use `templates/implementation-summary.md` and `templates/change-scope-check.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/implementation/evals.yaml`.
