# Project Discovery Method

## Evidence classes

| Class | Use when | Required trace |
|---|---|---|
| Observed | Directly confirmed from project files, a safe command, or repository history | File path, section, or exact command and concise result |
| User-provided | Supplied in the request or clarified by the user | Attribute it to the user and mark it unverified if not inspected |
| Inferred | A likely conclusion from observed evidence | Cite the supporting observations and state confidence/alternatives |
| Unknown | Evidence is absent, contradictory, stale, or inaccessible | State what evidence or owner decision would resolve it |

Do not turn an inference into an observed fact. A repository manifest can establish declared dependencies, but not prove that an integration works at runtime.

## Repository survey

Inspect only what is needed to establish project context:

1. **Identity and baseline:** selected path, repository name, branch and worktree state when Git exists, latest commit, top-level files, relevant local instructions.
2. **Platform and toolchain:** Flutter/Dart manifests and constraints, platform directories, SDK declarations, package manager files, lockfiles, CI setup.
3. **Architecture:** source tree, app entry points, major feature/module boundaries, state management, navigation, data/network layers, dependency injection, generated-code patterns.
4. **Quality and delivery:** test locations and naming, lint rules, build/test scripts, CI jobs, release/deployment clues. Report commands found; do not run mutating commands in discovery.
5. **Constraints and risks:** unsupported platform clues, old or missing tests, secret-handling boundaries, external services, assumptions, and decisions that belong to requirement analysis or design.

Use `rg --files` and targeted searches before opening files. Exclude `.env`, `.env.*`, credentials, private keys, tokens, user databases, dependency caches, generated outputs, and binary files. Do not use broad recursive dumps that might expose them.

## Flutter evidence guide

- `pubspec.yaml`: declared package name, SDK constraints, dependencies, dev dependencies, assets, fonts, and scripts if present.
- `analysis_options.yaml`: enabled lint configuration.
- `lib/`: source organization and actual app entry point. Inspect representative files; do not assume directory names imply architecture.
- `test/`, `integration_test/`: existing test layers and evidence of coverage. File presence alone does not prove tests pass.
- `android/`, `ios/`, `web/`, `windows/`, `macos/`, `linux/`: present platform scaffolds, not proof of supported or tested releases.
- CI and release files: configured commands and delivery paths, not proof that a recent run succeeded.

If the Flutter SDK is unavailable, record that limitation. Do not install SDKs or dependencies as part of discovery.

## Scope boundary

Discovery may describe current behavior when supported by code/docs. It does not decide desired behavior, acceptance criteria, architecture changes, task priority, or implementation approach. Put those in `requirement-analysis`, `technical-design`, or later Skills. Surface questions that block accurate discovery and preserve them as open questions.

## Output quality check

Before handing off, verify that each material claim has an evidence class, observed claims have a traceable reference, unknowns remain visible, no sensitive value is present, and no stage/gate has been marked complete solely because a draft was written.
