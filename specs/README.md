# FAES Specifications

These files are repository-local copies of the Gate A RC3 candidate Schema specifications. Gate A RC3 has not been formally frozen. The operational copies consumed by this repository's validators and tests live in `schemas/`.

`tests/test_acceptance_artifacts.py` checks that both directories contain the same `*.schema.json` files with identical contents. Confirm the authoritative release package and version compatibility during the final Gate A review; these candidate copies do not by themselves freeze Gate A.

- `workflow-state.schema.json`: workflow state snapshot, approval metadata, waiver evidence and history events.
- `skill-contract.schema.json`: Skill input/output and ownership contract.
- `gate-definition.schema.json`: declarative entry/exit gate definition.

JSON Schema validates structure. Cross-field workflow rules, transition policy and append-only history integrity require semantic validation and repository/CI controls; schema validation alone is not an authorization boundary.
