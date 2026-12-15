# Development Flow: Stage Gates

This reference expands the packaged `config/workflow.yaml` beside the Skill; it does not replace that configuration. The configured stage IDs, order, required artifacts, and approval flags are authoritative when they conflict with this guide.

| Order | Stage | Required artifacts | Approval required |
|---|---|---|---|
| 1 | `project_discovery` | `project_context` | No |
| 2 | `requirement_analysis` | `requirement_analysis`, `clarification_log` | Yes |
| 3 | `technical_design` | `technical_design` | Yes |
| 4 | `task_planning` | `task_plan` | Yes |
| 5 | `implementation` | `implementation_summary` | No |
| 6 | `code_review` | `review_report`, `qa_report` | Yes |
| 7 | `testing_acceptance` | `test_report`, `acceptance_record` | Yes |
| 8 | `release_delivery` | `release_record` | Yes |

An artifact is complete only when the file or accepted external evidence exists, is readable, and covers the stated purpose. A filename alone is not evidence.

## Stage requirements

### 1. Project discovery

- Entry: a user has identified a project or asks to assess a proposed project.
- Work: inspect repository structure, platform/framework, current architecture, build/test commands, relevant project instructions, and known constraints. Distinguish observed facts from assumptions.
- Exit: record `project_context`, including repository baseline, relevant conventions, toolchain, risks, and unknowns. Ask before resolving consequential unknowns by assumption.
- Approval: not required by config. A user may still set a project-specific approval.

### 2. Requirement analysis

- Entry: project context is available and the discovery stage is complete.
- Work: define goals, users/scenarios, in-scope/out-of-scope behavior, business rules, edge cases, non-functional needs, acceptance criteria, dependencies, and open questions.
- Exit: provide `requirement_analysis` and `clarification_log`; each requirement maps to an acceptance criterion or an explicit unresolved question. Identify material scope decisions.
- Approval: required. Do not design against unresolved business decisions that materially change scope.

### 3. Technical design

- Entry: requirement analysis artifacts exist and the required approval is recorded.
- Work: inspect impacted code and propose architecture, APIs/data, state/navigation, error handling, security, performance, compatibility, observability, and a test strategy. Compare options for consequential decisions.
- Exit: provide `technical_design` with decisions, alternatives, risks, dependencies, and unresolved questions.
- Approval: required before task planning relies on the design.

### 4. Task planning

- Entry: technical design is complete and approved.
- Work: decompose the approved design into ordered, reviewable tasks with dependencies, deliverables, and verification methods. Keep independent work visibly independent; do not hide unresolved dependencies.
- Exit: provide `task_plan` with completion definitions and risks.
- Approval: required before implementation begins.

### 5. Implementation

- Entry: an approved plan exists. Work only within the approved scope and user-authorized write paths.
- Work: implement tasks, keep changes reviewable, and record commands/results actually run. Escalate material design or requirement changes instead of silently expanding scope.
- Exit: provide `implementation_summary` with changed files, behavior, checks run, known gaps, and handoff baseline.
- Approval: not required by config, but user authorization for writes still applies.

### 6. Code review and QA

- Entry: implementation changes and summary are available.
- Code Review (`review_report`): inspect the actual diff for correctness, regressions, maintainability, security, and convention compliance. Report findings with severity and location. A test run alone is not a review.
- QA (`qa_report`): assess test coverage and quality risks across the workflow; identify missing test layers, unstable assumptions, and residual risk. QA evaluates the strategy and evidence, not only code style.
- Exit: both artifacts exist; blocking findings are resolved or explicitly returned to implementation; review scope and untested areas are stated.
- Approval: required by config.

### 7. Testing and acceptance

- Entry: code review/QA is complete and approved.
- Work: execute the agreed automated/manual tests and business acceptance steps. Record exact environment, commands, results, failures, and accepted limitations.
- Exit: provide `test_report` and `acceptance_record`. Never infer a pass from a test plan, historical result, or CI file. A human must make any approval required by config.
- Approval: required by config.

### 8. Release and delivery

- Entry: testing and acceptance are approved; release blockers are resolved.
- Work: prepare release notes, version/deployment/rollback details, delivery references, and post-release monitoring or follow-up actions appropriate to the project.
- Exit: provide `release_record` with what was released, where, when, by whom, verification evidence, and remaining risks. Do not publish or deploy without explicit authorization.
- Approval: required by config.

## Cross-stage quality rules

- QA is a continuous activity, not a ninth stage. Record newly found risks in the current stage artifact and carry them forward until resolved or accepted by an authorized human.
- Code Review examines the code changes. QA examines the adequacy of the quality strategy and risk coverage. Testing and Acceptance execute tests and confirm business outcomes.
- Entry gates check prerequisites, required upstream artifacts, and decisions. Exit gates check the current stage deliverables and unresolved blockers.
- A blocking check must pass before a gate can pass. A warning or informational check still needs an accurate status and evidence.
- A gate result is a separate state from stage execution and approval. Never collapse them into one status.
