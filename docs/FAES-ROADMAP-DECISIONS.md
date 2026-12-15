# FAES Roadmap Decisions

## 2026-12-15

### Local development milestone

At the project owner's request, development initially proceeded locally before connecting the GitHub remote. Treat the first six foundational Skills as the initial local-completion milestone: `development-flow`, `project-discovery`, `requirement-analysis`, `technical-design`, `task-planning`, and `implementation`. Build and validate them one at a time. The owner has granted standing authorization to continue through planned local work without per-Skill confirmation; record outcomes and stop only for a true blocker or a user-only action. After the first-six milestone, push to the GitHub repository selected by the project owner and verify CI before continuing the remaining 17 planned Skills, so later development receives remote CI feedback.

The project owner selected `HeroSwordDong/flutter_dev_flow` and explicitly authorized a public push on 2026-12-15 after the repository visibility was identified. Use that repository; do not create a second one.

### Gate A RC3 freeze

Decision: defer formal freeze. The `schemas/` and `specs/` schema files match, but repository documentation still identifies RC3 as a candidate and does not establish a complete authoritative specification package or a compatibility map across repository, schema, workflow, and adapter versions. Keep RC3 labeled as a candidate until those source-of-truth and compatibility questions are resolved and recorded. This decision was delegated to Codex by the project owner.

### development-flow acceptance

The project owner accepted `development-flow` 0.1.0 in Codex on 2026-12-15. A separate independent review remains pending; see `skills/development-flow/ACCEPTANCE.md` and `docs/DEVELOPMENT-FLOW-REVIEW-0.1.0.md`.

### First-six local milestone

On 2026-12-15, the first six foundational Skills reached local validation: 44 repository tests pass, all six contracts and 41 Eval cases are structurally valid, six runtime suites pass (41/41 cases), and the full Skill package previews 120 adapter targets. The owner-selected public repository now contains the milestone. GitHub Actions passes on Python 3.10, 3.11, and 3.12 (run #2, commit `ae60810`); native Cursor/Claude Code runtime evidence remains an external check.
