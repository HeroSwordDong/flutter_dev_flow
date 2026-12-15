# Flutter Page Method

## Design-to-source mapping

Translate approved page regions into the app's existing widget hierarchy. Before coding, identify the closest existing page, shared app bar/scaffold, spacing/color/text styles, localization source, component library, and route/state conventions. Cite exact source evidence in the implementation summary. Do not infer visual specs from a low-resolution screenshot or incomplete mockup; list uncertainty and request source/design clarification when it changes behavior or layout materially.

## State and interaction model

For every interactive control, identify the approved initial value, action, resulting state, loading/disabled behavior, success/error behavior, and persistence owner. Bind to existing models/providers/blocs/controllers as approved. When the approved design names a type, property, and method, the page proposal binds to those symbols even if their defining file is outside the task scope and is not in the tree. Do not add that file. Leave unnamed localization members as unresolved copy, and do not coin new localization identifiers. Keep rendering declarative and local UI state minimal. Do not add network calls, local persistence, analytics events, navigation, validation rules, or optimistic updates unless design and task specify them.

## Layout and accessibility

Use constraints and existing breakpoints; test narrow and wide layouts according to supported targets. Prefer existing design tokens and shared components. Keep content localizable, preserve text scaling, avoid fixed heights that clip text, and use directionality-aware spacing when localization/RTL is required. Give controls meaningful semantic labels and states; ensure the intended focus order and keyboard path. Treat these as design/code checks, not a substitute for platform-specific assistive-technology testing.

## Verification and review

Map widget tests or approved manual checks to acceptance IDs. Cover initial rendering, each specified interaction, empty/loading/error states, and responsive behavior where applicable. Run only checks authorized by the task; report actual test commands and results. Every response uses `templates/page-implementation-check.md`. When no file write and no test execution occurred, the scope section says no files changed, and the verification table says each check was not run. A code-only reply is incomplete. Review for route/state integration, theme consistency, overflow, hard-coded strings, unsupported assumptions, and accidental app-wide changes. Hand off to independent review and QA; do not mark the workflow stage complete.
