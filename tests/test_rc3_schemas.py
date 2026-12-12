import json
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def test_all_rc3_schemas_are_valid_draft_2020_12():
    for path in (ROOT / "schemas").glob("*.schema.json"):
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)


def test_skill_contract_example_matches_schema():
    schema = json.loads((ROOT / "schemas/skill-contract.schema.json").read_text())
    data = yaml.safe_load((ROOT / "examples/skill-contract.example.yaml").read_text())
    assert not list(Draft202012Validator(schema).iter_errors(data))


def test_gate_definition_example_matches_schema():
    schema = json.loads((ROOT / "schemas/gate-definition.schema.json").read_text())
    data = yaml.safe_load((ROOT / "examples/gate-definition.example.yaml").read_text())
    assert not list(Draft202012Validator(schema).iter_errors(data))


def test_approved_stage_requires_decision_metadata():
    schema = json.loads((ROOT / "schemas/workflow-state.schema.json").read_text())
    data = yaml.safe_load((ROOT / "examples/workflow-state.example.yaml").read_text())
    stage = data["stages"]["project_discovery"]
    stage["approval_status"] = "approved"
    assert list(Draft202012Validator(schema).iter_errors(data))


def test_waived_stage_requires_waiver_metadata():
    schema = json.loads((ROOT / "schemas/workflow-state.schema.json").read_text())
    data = yaml.safe_load((ROOT / "examples/workflow-state.example.yaml").read_text())
    stage = data["stages"]["project_discovery"]
    stage["execution_status"] = "waived"
    assert list(Draft202012Validator(schema).iter_errors(data))
