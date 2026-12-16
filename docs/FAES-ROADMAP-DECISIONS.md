# FAES Roadmap Decisions

## 2026-12-15

### Local development milestone

At the project owner's request, development initially proceeded locally before connecting the GitHub remote. Treat the first six foundational Skills as the initial local-completion milestone: `development-flow`, `project-discovery`, `requirement-analysis`, `technical-design`, `task-planning`, and `implementation`. Build and validate them one at a time. The owner has granted standing authorization to continue through planned local work without per-Skill confirmation; record outcomes and stop only for a true blocker or a user-only action. After the first-six milestone, push to the GitHub repository selected by the project owner and verify CI before continuing the remaining 17 planned Skills, so later development receives remote CI feedback.

The project owner selected `HeroSwordDong/flutter_dev_flow` and explicitly authorized a public push on 2026-12-15 after the repository visibility was identified. Use that repository; do not create a second one.

### Gate A RC3 freeze

Decision: defer formal freeze. The `schemas/` and `specs/` schema files match, but repository documentation still identifies RC3 as a candidate and does not establish a complete authoritative specification package or a compatibility map across repository, schema, workflow, and adapter versions. Keep RC3 labeled as a candidate until those source-of-truth and compatibility questions are resolved and recorded. This decision was delegated to Codex by the project owner.

On 2026-12-16 the RC3 candidate prose was aligned to the unchanged schemas, and a compatibility note was added for Gate A `1.0.0-rc3` with Gate B `0.6.0`. Freeze remains deferred. The review is `FAES-Gate-A-最终审查/08-FAES-Gate-A-RC3一致性复审.md`.

### development-flow acceptance

The project owner accepted `development-flow` 0.1.0 in Codex on 2026-12-15. A separate independent review remains pending; see `skills/development-flow/ACCEPTANCE.md` and `docs/DEVELOPMENT-FLOW-REVIEW-0.1.0.md`.

### First-six local milestone

On 2026-12-15, the first six foundational Skills reached local validation: 44 repository tests pass, all six contracts and 41 Eval cases are structurally valid, six runtime suites pass (41/41 cases), and the full Skill package previews 120 adapter targets. The owner-selected public repository now contains the milestone. GitHub Actions passes on Python 3.10, 3.11, and 3.12 (run #2, commit `ae60810`); native Cursor/Claude Code runtime evidence remains an external check.

### flutter-page-development runtime blocker

On 2026-12-15 the owner asked this session to continue the remaining local work. `flutter-page-development` already had its package, contract, and seven fixtures. Contract validation passed. A Codex CLI 0.166.0 runtime attempt exited before any agent turn because the account usage limit is reached until Jan 12th, 2027 2:00 AM. The owner then asked to evaluate with the current session model instead. The first run was 5/7. The skill was clarified so a named approved state binding stays in the page proposal, and a no-write response uses the implementation-check template. The rerun of `approved-page` and `write-boundary` passed. The suite is 7/7 under the current session model. The clarified skill was committed as `459570e` and GitHub Actions passed on Python 3.10, 3.11, and 3.12 ([run 49561185229](https://github.com/HeroSwordDong/flutter_dev_flow/actions/runs/49561185229)). A separate branch proved CI failure blocking and recovery; it was not merged. On 2026-12-15 the owner authorized naming the remaining Skills from their purpose and continuing without another naming decision. Build one complete package at a time. The sixteen names are:

1. `code-review` — inspect the implementation diff and write `review_report`.
2. `quality-assurance` — assess test strategy and residual risk in `qa_report`, distinct from code review.
3. `testing-acceptance` — execute agreed checks and write `test_report` plus `acceptance_record` without self-approval.
4. `release-delivery` — prepare `release_record` and do not publish without explicit authorization.
5. `figma-to-flutter` — translate an approved Figma frame into existing Flutter conventions.
6. `flutter-widget-development` — build one reusable widget inside the approved design system.
7. `flutter-navigation` — change routes only inside an approved navigation task.
8. `flutter-state-management` — change state ownership only inside an approved architecture task.
9. `flutter-theming` — change theme tokens without redesigning pages.
10. `flutter-localization` — add approved copy to existing localization resources.
11. `flutter-accessibility` — implement an approved accessibility task beyond a single page edit.
12. `api-client` — bind an approved API contract without inventing endpoints.
13. `dependency-change` — add or upgrade a package only with an approved plan and separate authorization.
14. `bugfix` — correct one confirmed defect inside its approved scope.
15. `architecture-change` — apply one approved structural revision.
16. `data-migration` — prepare a reversible data migration without running it in production unless explicitly authorized.
