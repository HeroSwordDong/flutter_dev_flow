# Requirement Analysis Method

## Evidence classes and traceability

Carry forward discovery evidence as observed, user-provided, inferred, or unknown. Cite each material requirement's source: user decision, existing product evidence, policy, or an explicit assumption awaiting validation. Do not treat current implementation behavior as the desired future behavior unless the user confirms it.

Assign stable IDs to functional requirements (`FR-nnn`), business rules (`BR-nnn`), non-functional requirements (`NFR-nnn`), and acceptance criteria (`AC-nnn`). Link every requirement to at least one acceptance criterion or a clarification question. Acceptance criteria must link back to the requirement they verify.

## Requirement dimensions

For each scenario that matters, identify:

1. Actor and goal.
2. Trigger, preconditions, and relevant existing project behavior.
3. Expected success outcome and user-visible state.
4. Alternate paths, validation failures, permission limits, offline/error cases, and recovery expectations where applicable.
5. Data and business rules without prescribing storage schema or APIs.
6. Acceptance evidence that can be observed by a user, reviewer, or test.

Also capture scope boundaries, dependencies, migration/compatibility needs, privacy/security constraints, accessibility, performance targets, localization, reliability, observability, and operational requirements when supported by the request or evidence.

## Acceptance criteria

- Prefer one observable outcome per criterion.
- Use explicit setup/action/expected-result phrasing when useful.
- Quantify a threshold only when the owner or existing authority supplies it.
- Avoid implementation prescriptions such as specific classes, state managers, endpoint paths, or database columns; route those to technical design.
- Include negative and boundary behavior for material risks.
- Mark whether each criterion is business acceptance, automated verification candidate, or both. Do not claim it has been tested.

## Clarification log and approval

For each question record an ID, question, why it matters, source of ambiguity, decision owner, impact if unresolved, due point, and status. Mark questions as blocking technical design when they change scope, business rules, security/privacy, key user flows, or acceptance outcomes. Low-impact questions may be deferred only with an owner and explicit rationale.

Present the complete requirement and clarification artifacts to the authorized human. Ask for approve, changes requested, or reject. The agent may recommend a decision but cannot record it as decided. A request to proceed, silence, or an AI's judgment is not approval.
