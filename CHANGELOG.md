# Changelog

## Unreleased

- Publish complete canonical Skill packages, including nested references and templates.
- Preflight package files and backup destinations before writes; reject source/target symlinks and unsafe backup paths.
- Add per-file atomic publication, recoverable package manifests, nested-file backup/rollback, and protection for post-publish user edits.
- Add development-flow contract, references, templates, and seven scored Eval cases.
- Enforce workflow identity continuity, stage retention, and append-only audit events when validating state transitions.

## 0.6.0 - 2026-12-13

- Align workflow state schema with FAES Gate A RC3 model.
- Add machine-readable Skill contract and Gate definition schemas.
- Add approval decision metadata, explicit waiver evidence and workflow history events.
- Add YAML examples and schema regression tests for all three contracts.
- Verify that repository-local `schemas/` and `specs/` Schema copies remain identical.
- Update workflow semantic validation to use `severity`, verify audit event ID uniqueness, and permit explicitly approved non-blocking waivers without weakening blocking gates.


## 0.5.0

- Make Skill publication two-phase: preflight every source and destination before any write.
- Abort the entire publication when any adapter has an unmanaged conflict or unsafe destination.
- Reject destination paths and symlink resolutions that escape the selected project root.
- Strengthen rollback preflight so all targets and backup files are validated before any restore/delete operation.
- Add regression tests for partial-publication prevention, symlink path escape, and all-target rollback prevalidation.
- Expand CI Python compatibility matrix to 3.10, 3.11 and 3.12.
- Update Gate B local verification evidence and acceptance checklist statuses.

## 0.4.0

- Add Gate B acceptance checklist and GitHub Actions CI workflow.
- Add pytest import compatibility and adapter contract validation.
- Harden rollback manifest path validation.

## 0.3.0

- Add CI workflow, adapter contract validation, synchronization reports and backup/rollback support.

## 0.2.0

- Add workflow semantic validation, state transition checks and automated tests.

## Unreleased — Implementation Skill

- Added the `implementation` Skill package with contract, implementation guidance, handoff templates, and seven Codex CLI Eval scenarios.
- Added explicit task-scope, verification truthfulness, workflow-state ownership, and side-effect boundaries.

## Unreleased — CI compatibility

- Point pip cache hashing at `requirements-dev.txt`, which is the project dependency file.
- Update checkout and setup-python workflow actions to their current Node 24-compatible major releases.
