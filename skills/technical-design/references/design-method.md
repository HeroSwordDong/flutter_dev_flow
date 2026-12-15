# Technical Design Method

## Traceability and evidence

Treat the approved requirement baseline and accepted project context as design inputs. Mark code and configuration observations with paths. Label proposed behavior as design, not current behavior. Link each decision to requirement IDs and each test strategy item to acceptance criteria or a stated risk.

## Design areas

Address only what the scope needs:

1. System boundaries, modules, ownership, and integration points.
2. Data lifecycle, persistence, migration, synchronization, and consistency.
3. API contracts, authentication/authorization, validation, versioning, and error behavior.
4. UI state, navigation, loading/empty/error/offline behavior.
5. Security/privacy, threat assumptions, secret handling, auditability, and retention.
6. Performance, reliability, scalability, accessibility, localization, and supported platform compatibility.
7. Observability, rollout, rollback, support, and operational dependencies.
8. Verification strategy: unit, widget, integration, contract, end-to-end, security, performance, and manual tests as applicable.

Do not add complexity to sections that are irrelevant. State why they are out of scope when their omission could be misunderstood.

## Alternatives and decision quality

For consequential choices, compare at least the plausible options against explicit criteria: requirement fit, consistency with current architecture, complexity, security/privacy, performance, compatibility, operational cost, reversibility, and unknown dependencies. Recommend one option with rationale and confidence. Keep the decision pending until the authorized human accepts it.

Avoid false precision. Do not invent benchmark numbers, availability targets, provider capabilities, API behavior, or platform support. Identify the evidence needed to confirm each unknown.

## Risk and readiness review

- List each risk with likelihood/impact when supported, mitigation, owner, and residual uncertainty.
- Identify decisions that block task planning or implementation.
- Note migration, backward compatibility, data recovery, rollout, and rollback needs.
- Confirm no requirement was silently weakened or expanded.
- A design document and test plan are not evidence that implementation or tests exist.
