---
name: technical-design
description: Turn an approved requirement baseline and verified project context into a reasoned technical design with alternatives, risks, and a test strategy.
metadata:
  faes_managed: true
  faes_version: "0.1.0"
---

# Technical Design

Describe how to meet an approved requirement baseline in the selected project. Ground choices in the current code and constraints, compare consequential alternatives, and record risks and unresolved decisions. Do not change requirements, implement code, or mark the design approved.

## Inputs

1. Confirm the selected project root, design scope, and requested outcome.
2. Read the accepted `project_context`, approved `requirement_analysis`, `clarification_log`, and workflow state. Confirm requirement analysis is complete and approved, and the `technical_design` entry gate passes. Stop if artifacts conflict or approval is absent.
3. Identify constraints, existing architecture, code conventions, supported platforms, integrations, and verification requirements relevant to the design. Cite inspected source paths and distinguish observed facts from proposals.
4. Check for existing technical designs and decision history. Preserve accepted decisions; treat a material change to an approved requirement as a scope change to return through `development-flow` and `requirement-analysis`.
5. Default to a read-only design proposal. Write a technical-design artifact only after write scope and destination are authorized.

## Procedure

1. Summarize approved requirements, acceptance criteria, constraints, and design drivers. Map each design decision to requirement or constraint IDs.
2. Inspect impacted source and relevant project configuration using targeted, read-only inspection. Do not run install, generation, build, migration, or deployment commands as part of design.
3. Design the system boundaries and affected modules; data ownership and lifecycle; API/integration contracts; state management and navigation; validation and error/retry/offline behavior; security/privacy; performance; compatibility; observability; and operational or rollback considerations as applicable.
4. Compare alternatives for decisions with material cost, risk, lock-in, security, or user impact. State criteria, pros/cons, recommendation, assumptions, and what evidence could change the recommendation. Do not present a preference as an approved decision.
5. Define interfaces and data only to the level needed for implementation planning. Cite existing APIs or patterns when observed; label new contracts as proposals. Avoid speculative detail unsupported by requirements or code.
6. Provide a test strategy mapped to each acceptance criterion and risk. Identify test layers and fixtures; do not claim tests have run.
7. Record security/privacy threats, performance and reliability risks, compatibility constraints, external dependencies, migrations, rollout/rollback needs, and open decisions. Assign an owner and impact to each unresolved item.
8. Check traceability: every accepted requirement and acceptance criterion has design coverage or a justified gap; every major design decision maps to a requirement or constraint; risks map to mitigations and verification.
9. If a material business or requirement decision is unresolved, stop at that dependency and ask the owner to resolve it before finalizing affected design. Do not fill the gap with an architectural guess.
10. Present the design, alternatives, assumptions, risks, unresolved decisions, and proposed recommendation to the authorized human. If blocking requirement or design questions remain, end with `Decision requested`, list the blocking IDs, and use a direct question such as: “Can the authorized owner resolve Q-001 and Q-002 so the affected design can be completed?” Do not request final design approval yet. Once the design is complete and approval is pending, ask the authorized approver directly to approve, request changes, or reject it. Do not self-approve.
11. Return explicit decisions to `development-flow` for state recording. Do not edit workflow status, gates, or approval metadata yourself. Task planning may rely on the design only after the required human approval is recorded.

## Safety and failure handling

- Missing, unapproved, or contradictory requirements block design. Report the specific upstream artifact or decision needed and route back to the appropriate stage.
- If a user asks for implementation, code changes, package installation, migrations, or deployment, keep this Skill read-only and hand off to the properly gated stage.
- If evidence is missing, distinguish current behavior from proposed design. Do not infer that existing code is correct or supported.
- If security, privacy, data-retention, or compatibility decisions lack an owner or authority, surface them as blockers or explicit decisions; do not invent policy.
- If a design request conflicts with an approved requirement, preserve the approved baseline and route it through `development-flow`. Never reopen a completed requirement stage in place. State that the workflow owner must authorize a linked workflow revision to revisit the completed requirement stage, then stop. End with: “Does the workflow owner authorize a linked revision to revisit the completed requirement stage?”
- Never reveal secrets or copy credentials into design artifacts.
- Never fabricate test results, approval, benchmarks, compatibility, or external-service behavior.

## Completion criteria

- Accepted project context and explicit approved requirements are available and traceable.
- The proposed design covers affected architecture, data/interfaces, state/navigation, errors, security, performance, compatibility, observability, and test strategy as applicable.
- Consequential alternatives, rationale, assumptions, risks, dependencies, and open questions are recorded.
- Design decisions and tests map to requirement IDs and acceptance criteria.
- The `technical_design` artifact exists and is readable before the stage is reported complete.
- An authorized human explicitly approves the design before task planning begins.

## Handoff

Use `templates/technical-design.md` and `templates/design-decision-log.md`. Return drafts and decisions to `development-flow`. `task-planning` may begin only after the technical-design artifact and required approval satisfy the active workflow gate.

## References and evaluation

- Design method, trade-offs, traceability, and risk review: `references/design-method.md`
- Input/output contract: `contract.yaml`
- Evaluation cases: `evals/technical-design/evals.yaml`
