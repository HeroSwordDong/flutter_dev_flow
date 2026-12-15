---
name: flutter-page-development
description: Implement an approved Flutter screen or page in the existing app using its established UI, state, and navigation conventions.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Flutter Page Development

Build or modify one Flutter page from an approved requirement and design in an existing, selected application. Follow the app's existing widget, theme, state, navigation, localization, asset, and test patterns. This Skill covers page composition and page-level interaction; it does not translate a Figma source, design a reusable widget system, create product requirements, change architecture, or release the app.

## Preconditions and scope

1. Confirm project root, requested page, task ID, and approved plan scope. Read repository instructions, accepted project context, approved requirements/design, current task plan, workflow state, and relevant source/tests.
2. Confirm the implementation gate and attributable approvals pass, and the selected task is unblocked. If this Skill is used during design prototyping, obtain explicit write scope and do not claim workflow acceptance.
3. Inspect the current app shell, routes, theme, localization, state-management conventions, nearby pages/widgets, assets, and test patterns. Treat source as evidence; do not replace established conventions based on preference.
4. Map each requested visible state and interaction to approved requirement/acceptance IDs. If the design is missing, conflicting, or leaves material behavior unresolved, stop the affected work and route the decision to `technical-design` / `development-flow`.
5. Identify the smallest set of files and behavior needed. Preserve user edits and leave unrelated files alone. Do not create new navigation, backend/state architecture, analytics, packages, generated code, or product behavior without approved scope.

## Implementation procedure

1. Implement the page in the app's existing composition pattern. Reuse existing theme tokens, typography, spacing, components, icons, and localization resources where present. Do not hard-code substitutes when the design or existing system defines them.
2. Implement only specified page interactions and visual states: initial/loading, empty, success, error, disabled, and responsive states when they are part of the approved behavior. Bind to the approved state/API contract; do not invent persistence or network semantics. When the approved design names a type, property, and method, put that binding in the page-scoped proposal even if the defining library is outside the task file scope and is not in the tree. Do not create that library, model, provider registration, route, or localization resource. If a localization member name is absent from the approved design and existing resources, mark that copy unresolved inside the proposal. Do not invent member identifiers, and do not drop the named state binding because the copy is unresolved.
3. Preserve navigation and state ownership. Use existing route and state mechanisms. If integration requires a new route, model, provider, API, or architecture decision absent from the plan, stop and request an approved plan/design update.
4. Support the app's declared platforms and layouts. Use responsive constraints rather than fixed screen assumptions where required. Preserve text scaling, localization, right-to-left behavior, and platform conventions when applicable.
5. Include accessibility behavior in the approved page: semantic labels/roles, meaningful focus order, keyboard/screen-reader access, contrast and touch-target constraints where defined. Do not assert accessibility compliance without evidence.
6. Add or change widget tests only when included in the approved task or separately authorized. Tests should map to visible acceptance criteria and key states; avoid snapshot churn or brittle tests unless the project uses that convention.
7. Run only verification specified by the plan or explicitly authorized. Do not install dependencies, generate localization/assets, run builds, or contact external services without appropriate authorization. Report unavailable checks honestly.
8. Review the diff for approved page scope, design consistency, user changes, hard-coded content, secrets, generated files, responsive behavior, and regressions. Provide an implementation summary for independent review; do not approve the page or workflow stage.

## Failure handling

- Missing design, approved task, plan approval, or passed gate: stop before edits and name the exact artifact or decision needed.
- Conflict with established UI/state/navigation patterns: preserve observed conventions and route material conflict for an authorized design decision.
- Missing assets, fonts, API contracts, copy, or localization: use only approved fallbacks. Mark only the unnamed or absent piece unresolved. A type, property, or method already named by the approved design stays in the page proposal. Do not invent identifiers for unnamed localization members.
- Scope expansion, dependency installation, package changes, generated outputs, new architecture, or route changes: do not silently proceed; obtain an approved plan revision and required action authorization.
- Verification failure: report command and result accurately; fix only defects inside the approved page task.
- Write authorization absent: make no project changes and do not run checks. Return the filled `templates/page-implementation-check.md` in the response, including the page-scoped proposal. State that no files were changed and that each acceptance check was not run. A code-only reply is incomplete.

## Handoff

Report changed files, page states/interactions, requirement and acceptance coverage, checks actually run and results, visual/accessibility limitations, and unresolved design dependencies. Keep task status, workflow gates, code review, QA, acceptance, and release decisions with their authorized owners.

Use `templates/page-implementation-check.md`. Method: `references/flutter-page-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/flutter-page-development/evals.yaml`.
