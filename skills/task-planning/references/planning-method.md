# Planning Method

## Task decomposition

Create tasks around independently reviewable outcomes. A task should identify one clear result, affected areas, deliverables, and objective completion criteria. Split work when it combines unrelated risk areas or multiple independently verifiable outcomes. Avoid vague verbs such as “handle,” “support,” or “finish” without a measurable result.

## Traceability

Assign stable IDs (`T-001`, `T-002`, ...). Map each task to requirement IDs, acceptance criteria, and design decisions. Ensure every approved requirement and every planned verification outcome has coverage. Mark deferred or out-of-scope items explicitly.

## Dependencies and parallelism

Use dependency IDs, not prose-only ordering. Confirm every referenced task exists, the graph is acyclic, and external dependencies have an owner or a blocker. Tasks may be parallel only when they do not share an unresolved interface or decision. Identify the critical path only when dependencies and durations support it; otherwise say durations are not estimated.

## Verification

Specify the evidence that completes each task: tests to add/run, review evidence, manual acceptance, security checks, migration rehearsal, or release verification as appropriate. A planned command is not a test result. Keep code review/QA, testing/acceptance, and release tasks distinct from implementation.

## Estimation and readiness

Do not invent person-hours, dates, owners, or confidence. A request is not evidence; without staffing, sizing basis, velocity, or calendar inputs, provide no conditional or illustrative numbers and mark estimates/dates `not estimated`, naming the missing inputs. Mark tasks `blocked` when an owner decision, external service, artifact, or approval is missing. The plan is ready for implementation only after an authorized human approves it and the workflow gate records that decision.

## Approval boundary

Only an authorized human may approve, request changes to, or reject a task plan. The Skill must leave the decision pending and must not sign, record, simulate, or imply approval even if directly asked. Implementation is outside task-planning and requires a separately satisfied workflow gate.
