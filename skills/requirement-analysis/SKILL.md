---
name: requirement-analysis
description: Turn an approved project context and user request into traceable requirements, acceptance criteria, and an explicit clarification log.
metadata:
  faes_managed: true
  faes_version: "0.1.0"
---

# Requirement Analysis

Define what the product or change must do before technical design. Make requirements testable and traceable. Preserve uncertainty as questions; do not convert assumptions into approved scope or make design and implementation decisions.

## Inputs

1. Confirm the selected project root, requested outcome, and affected users or feature area.
2. Read the accepted `project_context` artifact and the workflow state. Confirm `project_discovery` is complete and the `requirement_analysis` entry gate is passed. If evidence or approval is missing, stop and report the blocker.
3. Gather user-provided product goals, scenarios, policies, constraints, priorities, and known dependencies. Identify who owns unresolved business decisions and who may approve requirements.
4. Check for existing requirements and clarification logs. Preserve prior decisions and history; do not overwrite an accepted baseline silently.
5. Default to drafting in the response. Create or update project files only when the user has authorized the write scope and the destination is clear.

## Procedure

1. Restate the problem, target users, desired outcomes, and evidence sources. Separate user statements from facts in `project_context`.
2. Define scope: in-scope capabilities, explicit out-of-scope behavior, actors, preconditions, primary/alternate/error scenarios, business rules, data needs, and dependencies.
3. Capture non-functional requirements only where evidence or user direction supports them: performance, security/privacy, accessibility, compatibility, reliability, observability, localization, and operational constraints. Mark missing targets as questions; do not invent thresholds.
4. Give each requirement a stable identifier (for example `FR-001`, `NFR-001`, `BR-001`) and link it to one or more measurable acceptance criteria (`AC-001`). Criteria should state observable conditions and outcomes without prescribing architecture.
5. Record assumptions as provisional, with owner and validation point. Record contradictions with both sources and ask which is authoritative. Never silently resolve material conflict.
6. Use `references/analysis-method.md` and the packaged templates to prepare `requirement_analysis` and `clarification_log`. Each unresolved question must include its decision owner, impact if unanswered, and whether it blocks design or scope approval.
7. Keep design choices, API contracts, data schemas, class/module structure, implementation tasks, and test execution out of this stage. Identify them as topics for later Skills when relevant.
8. Review traceability: every in-scope requirement maps to an acceptance criterion or an explicit open question; criteria map back to requirements; exclusions and dependencies are visible.
9. Present both artifacts, scope boundaries, unresolved questions, assumptions, risks, and a proposed decision to the authorized human approver. If approval is pending, include a final `Decision requested` paragraph with a direct question. When no approver is named, use: “Who is the authorized approver, and do they approve this requirement baseline, request changes, or reject it?” Stating that approval is pending is not a substitute for asking for the decision. Approval is a separate human action; never approve the work yourself or infer approval from a request to continue.
10. Create the two requirement artifacts only after authorized writes. Return any human decision and evidence to `development-flow` for state recording; do not edit workflow state yourself. A complete draft is not an approved requirement baseline. Do not advance to technical design until required artifacts exist and the configured approval is recorded.
11. In the final response, if approval is pending, end with the direct `Decision requested` question. Do not end with only a status statement.

## Safety and failure handling

- If project discovery is missing, incomplete, or contradicted by repository evidence, stop requirement progression and return the project to discovery.
- If the user asks for design or code while asking for requirements, finish only requirement analysis and identify the next Skill.
- If material business decisions remain unresolved, keep them in the clarification log and state their downstream impact; do not claim design is eligible when the gate requires approval.
- If the user asks the AI to approve, explain that only an authorized human can decide. Ask for that decision and never write approval metadata on their behalf.
- If stakeholder sources conflict, retain both references and request an owner decision.
- If write authorization or destination is unclear, keep drafts in the response and ask before editing project files.
- Never fabricate project facts, requirements, acceptance thresholds, decisions, approvers, evidence, timestamps, or test results.

## Completion criteria

- Accepted project context and valid discovery handoff are available.
- Requirements, exclusions, user/scenario coverage, business rules, edge cases, NFRs, dependencies, risks, and unknowns are represented at an appropriate level.
- Every requirement is traceable to acceptance criteria or a stated unresolved question.
- `requirement_analysis` and `clarification_log` exist, are readable, and reflect the same decisions.
- Required approval is an explicit, attributable human decision; the Skill has not approved its own output.
- The handoff says whether technical design is eligible or identifies the blocking decision/artifact.

## Handoff

Use `templates/requirement-analysis.md` and `templates/clarification-log.md`. Return drafts and decisions to `development-flow`. `technical-design` may start only after requirements are complete and approved under the active workflow.

## References and evaluation

- Requirement decomposition, traceability, and question handling: `references/analysis-method.md`
- Input/output contract: `contract.yaml`
- Evaluation cases: `evals/requirement-analysis/evals.yaml`
