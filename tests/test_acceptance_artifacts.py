from pathlib import Path
import json
import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def test_repository_schema_copies_are_in_sync():
    schemas_dir = ROOT / "schemas"
    specs_dir = ROOT / "specs"
    schema_names = {path.name for path in schemas_dir.glob("*.schema.json")}
    spec_schema_names = {path.name for path in specs_dir.glob("*.schema.json")}

    assert schema_names
    assert spec_schema_names == schema_names
    for name in schema_names:
        assert (specs_dir / name).read_bytes() == (schemas_dir / name).read_bytes()


def test_development_flow_support_files_match_canonical_sources():
    copies = {
        "config/workflow.yaml": "skills/development-flow/config/workflow.yaml",
        "config/state-transitions.yaml": "skills/development-flow/config/state-transitions.yaml",
        "schemas/workflow-state.schema.json": "skills/development-flow/schemas/workflow-state.schema.json",
        "scripts/validate_workflow.py": "skills/development-flow/scripts/validate_workflow.py",
    }
    for canonical, packaged in copies.items():
        assert (ROOT / packaged).read_bytes() == (ROOT / canonical).read_bytes()


def test_canonical_skill_contracts_and_eval_manifests_validate():
    schema = json.loads((ROOT / "schemas/skill-contract.schema.json").read_text(encoding="utf-8"))
    for contract_path in sorted((ROOT / "skills").glob("*/contract.yaml")):
        contract = yaml.safe_load(contract_path.read_text(encoding="utf-8"))
        errors = list(Draft202012Validator(schema).iter_errors(contract))
        assert not errors, f"{contract_path}: {errors}"
        suite_path = ROOT / contract["eval_suite"]
        suite = yaml.safe_load(suite_path.read_text(encoding="utf-8"))
        case_ids = [case["id"] for case in suite["cases"]]
        assert len(case_ids) == len(set(case_ids)), suite_path
        for case in suite["cases"]:
            assert (suite_path.parent / case["fixture"]).exists()


def test_ci_workflow_contains_required_quality_steps():
    workflow = (ROOT / ".github/workflows/faes-ci.yml").read_text(encoding="utf-8")
    for required in (
        "actions/checkout@v7",
        "actions/setup-python@v7",
        "python scripts/validate_workflow.py",
        "python scripts/validate_adapters.py",
        "python -m pytest -q",
        "scripts/sync_skills.py",
    ):
        assert required in workflow


def test_gate_b_acceptance_checklist_does_not_claim_passed():
    assert False, "intentional CI block probe"
    checklist = (ROOT / "docs/GATE-B-ACCEPTANCE.md").read_text(encoding="utf-8")
    assert "pending_external" in checklist
    assert "不能替代 GitHub Actions 实际运行" in checklist
    assert "验收结论：`pending_external`" in checklist
