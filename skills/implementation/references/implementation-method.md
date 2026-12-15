# Implementation Method

## Establish authorization

Implementation consumes a task plan; it does not create or approve one. Resolve one task ID to its approved plan version, requirement and design baseline, dependency state, workflow gate, authorized write scope, and verification steps. Approval must be attributable to the authorized human in workflow evidence. Conversation wording alone does not override missing/stale/conflicted workflow evidence.

## Bound the change

Inspect repository instructions and status before edits. Separate pre-existing user changes from the task diff. Map each changed file and behavior to an approved deliverable. Prefer the smallest change that satisfies the acceptance criteria and local conventions. Stop when behavior needs a new requirement/design decision or dependencies are unresolved.

## Verification

Follow the task plan's verification. Add or change tests only when the approved task includes them or separate authorization is given. Distinguish planned checks from checks actually run. Record command, relevant result, and environment limitations. Never convert a failed, skipped, or unavailable check into a pass claim. Do not install tools, access external services, or perform migrations/deployments/production actions without explicit action-specific authorization.

## Diff and handoff

Review the final diff for unrelated edits, generated artifacts, secrets, and scope changes. Summarize implementation, acceptance-criterion mapping, checks and results, known gaps, and reviewer handoff. Do not update the task plan, workflow state, gate, completion status, review decision, or acceptance record; return those decisions to their owners.
