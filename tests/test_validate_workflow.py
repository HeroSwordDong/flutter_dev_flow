from copy import deepcopy
import json
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator
from scripts.validate_workflow import semantic_errors
ROOT = Path(__file__).resolve().parents[1]
STATE = yaml.safe_load((ROOT / "examples/workflow-state.example.yaml").read_text())
WORKFLOW = yaml.safe_load((ROOT / "config/workflow.yaml").read_text())["workflow"]
SCHEMA = json.loads((ROOT / "schemas/workflow-state.schema.json").read_text())

def test_example_passes_schema_and_semantics():
    assert list(Draft202012Validator(SCHEMA).iter_errors(STATE)) == []
    assert semantic_errors(STATE, WORKFLOW) == []

def test_completed_stage_requires_passed_or_validly_waived_exit_gate():
    data = deepcopy(STATE)
    stage = data["stages"]["requirement_analysis"]
    stage["execution_status"] = "completed"
    stage["approval_status"] = "approved"
    stage["approval"] = {"actor": "reviewer", "decided_at": "2026-12-12T08:00:00Z"}
    assert any("requires a passed or validly waived exit_gate" in e for e in semantic_errors(data, WORKFLOW))

def test_next_stage_requires_previous_completed():
    data = deepcopy(STATE)
    data["stages"]["technical_design"] = deepcopy(data["stages"]["requirement_analysis"])
    assert any("prerequisite stage requirement_analysis must be completed or waived" in e for e in semantic_errors(data, WORKFLOW))

def test_unknown_stage_is_rejected():
    data = deepcopy(STATE)
    data["stages"]["made_up"] = deepcopy(data["stages"]["project_discovery"])
    assert any("not defined" in e for e in semantic_errors(data, WORKFLOW))

def test_passed_gate_cannot_have_failed_blocking_check():
    data = deepcopy(STATE)
    data["stages"]["project_discovery"]["exit_gate"]["checks"][0]["status"] = "failed"
    assert any("passed gate has" in e for e in semantic_errors(data, WORKFLOW))


def test_valid_transition_is_accepted():
    from scripts.validate_workflow import transition_errors
    policy = yaml.safe_load((ROOT / "config/state-transitions.yaml").read_text())
    before = deepcopy(STATE)
    after = deepcopy(STATE)
    before["stages"]["requirement_analysis"]["execution_status"] = "not_started"
    before["stages"]["requirement_analysis"]["entry_gate"]["status"] = "not_evaluated"
    before["stages"]["requirement_analysis"]["entry_gate"]["checks"][0]["status"] = "not_evaluated"
    after["stages"]["requirement_analysis"]["execution_status"] = "in_progress"
    assert transition_errors(before, after, policy) == []


def test_invalid_terminal_transition_is_rejected():
    from scripts.validate_workflow import transition_errors
    policy = yaml.safe_load((ROOT / "config/state-transitions.yaml").read_text())
    before, after = deepcopy(STATE), deepcopy(STATE)
    before["stages"]["project_discovery"]["execution_status"] = "completed"
    after["stages"]["project_discovery"]["execution_status"] = "in_progress"
    assert any("completed -> in_progress is not allowed" in e for e in transition_errors(before, after, policy))


def test_active_stage_requires_all_prerequisite_stages_in_snapshot():
    data = deepcopy(STATE)
    data["stages"].pop("project_discovery")
    assert any("prerequisite stage project_discovery is missing" in e for e in semantic_errors(data, WORKFLOW))


def test_rc3_example_passes_schema_and_semantics():
    from pathlib import Path
    import subprocess, sys
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run([sys.executable, str(root / "scripts/validate_workflow.py")], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_duplicate_history_event_ids_are_rejected():
    from pathlib import Path
    import yaml
    from scripts.validate_workflow import semantic_errors
    root = Path(__file__).resolve().parents[1]
    data = yaml.safe_load((root / "examples/workflow-state.example.yaml").read_text())
    data["history"].append(dict(data["history"][0]))
    workflow = yaml.safe_load((root / "config/workflow.yaml").read_text())["workflow"]
    assert any("event_id values must be unique" in e for e in semantic_errors(data, workflow))


def test_completed_stage_may_use_explicitly_waived_nonblocking_gate():
    from pathlib import Path
    import yaml
    from scripts.validate_workflow import semantic_errors
    root = Path(__file__).resolve().parents[1]
    data = yaml.safe_load((root / "examples/workflow-state.example.yaml").read_text())
    stage = data["stages"]["project_discovery"]
    stage["exit_gate"] = {
        "status": "waived",
        "checks": [{
            "id": "optional_context_link",
            "type": "human",
            "severity": "warning",
            "status": "waived",
            "evidence": [],
            "waiver": {"reason": "Not applicable to this repository", "approved_by": "tech-lead", "approved_at": "2026-12-12T07:20:00Z"}
        }]
    }
    workflow = yaml.safe_load((root / "config/workflow.yaml").read_text())["workflow"]
    assert not semantic_errors(data, workflow)


def test_gate_running_transition_is_supported():
    from scripts.validate_workflow import transition_errors
    policy = yaml.safe_load((ROOT / "config/state-transitions.yaml").read_text())
    before, after = deepcopy(STATE), deepcopy(STATE)
    before["stages"]["requirement_analysis"]["entry_gate"]["status"] = "running"
    after["stages"]["requirement_analysis"]["entry_gate"]["status"] = "passed"
    assert transition_errors(before, after, policy) == []
