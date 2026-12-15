# FAES Infrastructure Tests

- `test_validate_workflow.py`: workflow schema, semantic rules and snapshot transitions.
- `test_sync_skills.py`: full-package publication, nested-file backup/rollback, dry-run, managed/unmanaged conflict protection, and path safety.
- `test_acceptance_artifacts.py`: repository Schema mirrors and packaged development-flow support files match canonical sources.
- `test_adapters.py`: Cursor, Codex and Claude Code adapter directory contracts.

Run with `python -m pytest -q`. CI runs these tests plus standalone validators and a non-mutating Skill sync plan.
