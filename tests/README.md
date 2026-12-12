# FAES Infrastructure Tests

- `test_validate_workflow.py`: workflow schema, semantic rules and snapshot transitions.
- `test_sync_skills.py`: dry-run behavior, managed/unmanaged overwrite protection and apply behavior.
- `test_adapters.py`: Cursor, Codex and Claude Code adapter directory contracts.

Run with `python -m pytest -q`. CI runs these tests plus standalone validators and a non-mutating Skill sync plan.
