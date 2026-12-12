#!/usr/bin/env python3
"""Validate FAES workflow state structure and cross-field semantics."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from typing import Any
import yaml
from jsonschema import Draft202012Validator
ROOT = Path(__file__).resolve().parents[1]

def load_yaml(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))

def gate_errors(gate: dict[str, Any], path: str) -> list[str]:
    errors = []
    status, checks = gate["status"], gate["checks"]
    blocking = [c for c in checks if c["severity"] == "blocking"]
    if status == "passed" and any(c["status"] not in ("passed", "waived") for c in blocking):
        errors.append(f"{path}: passed gate has an unresolved or failed blocking check")
    if status == "failed" and not any(c["status"] == "failed" for c in blocking):
        errors.append(f"{path}: failed gate must contain at least one failed blocking check")
    if status == "waived":
        if not any(c["status"] == "waived" for c in checks):
            errors.append(f"{path}: waived gate requires at least one explicitly waived check")
        if any(c["status"] != "waived" for c in blocking):
            errors.append(f"{path}: waived gate cannot contain unresolved blocking checks")
    for index, check in enumerate(checks):
        if check["status"] == "waived" and "waiver" not in check:
            errors.append(f"{path}.checks[{index}]: waived check requires waiver evidence")
        if check["severity"] == "blocking" and check["status"] == "waived" and check.get("waiver", {}).get("approved_by"):
            errors.append(f"{path}.checks[{index}]: blocking checks cannot be waived")
    return errors

def semantic_errors(data: dict[str, Any], workflow: dict[str, Any]) -> list[str]:
    errors = []
    known = {item["id"]: item for item in workflow["stages"]}
    stages = data["stages"]
    if data["current_stage"] not in stages:
        errors.append(f"current_stage {data['current_stage']} is not present in stages")
    event_ids = [event["event_id"] for event in data.get("history", [])]
    if len(event_ids) != len(set(event_ids)):
        errors.append("history.event_id values must be unique")
    for stage_id in stages:
        if stage_id not in known:
            errors.append(f"stages.{stage_id}: stage is not defined in config/workflow.yaml")
    if errors: return errors
    ordered = sorted((known[s]["order"], s) for s in stages)
    configured_by_order = {item["order"]: item["id"] for item in workflow["stages"]}
    for order, stage_id in ordered:
        for prior_order in range(1, order):
            prior_id = configured_by_order[prior_order]
            if prior_id not in stages:
                errors.append(f"stages.{stage_id}: prerequisite stage {prior_id} is missing from the state")
            elif stages[prior_id]["execution_status"] not in ("completed", "waived"):
                errors.append(f"stages.{stage_id}: prerequisite stage {prior_id} must be completed or waived")
    for stage_id, state in stages.items():
        cfg, prefix = known[stage_id], f"stages.{stage_id}"
        execution, approval = state["execution_status"], state["approval_status"]
        entry, exit_gate = state["entry_gate"], state["exit_gate"]
        errors.extend(gate_errors(entry, f"{prefix}.entry_gate"))
        errors.extend(gate_errors(exit_gate, f"{prefix}.exit_gate"))
        if execution in ("in_progress", "completed") and entry["status"] not in ("passed", "waived"):
            errors.append(f"{prefix}: {execution} stage requires a passed or validly waived entry_gate")
        if execution == "completed" and exit_gate["status"] not in ("passed", "waived"):
            errors.append(f"{prefix}: completed stage requires a passed or validly waived exit_gate")
        if execution == "completed" and cfg["approval_required"] and approval != "approved":
            errors.append(f"{prefix}: completed stage requires approval_status=approved")
        if not cfg["approval_required"] and approval not in ("not_required", "approved"):
            errors.append(f"{prefix}: approval is not required by workflow config")
        if execution == "completed" and not cfg["approval_required"] and approval not in ("not_required", "approved"):
            errors.append(f"{prefix}: completed stage has invalid approval_status")
        if approval == "approved" and exit_gate["status"] not in ("passed", "waived"):
            errors.append(f"{prefix}: approval cannot be approved before exit_gate passes or is validly waived")
        if approval in ("approved", "changes_requested", "rejected") and "approval" not in state:
            errors.append(f"{prefix}: terminal approval decision requires actor and timestamp metadata")
        if execution == "waived" and "stage_waiver" not in state:
            errors.append(f"{prefix}: waived stage requires reason, approver and timestamp")
        if execution == "blocked" and not any(g["status"] in ("failed", "blocked") for g in (entry, exit_gate)):
            errors.append(f"{prefix}: blocked stage requires a failed or blocked entry_gate or exit_gate")
        if execution == "waived" and (entry["status"] != "waived" or exit_gate["status"] != "waived"):
            errors.append(f"{prefix}: waived stage requires both gates to be waived")
    return errors

def transition_errors(previous: dict[str, Any], current: dict[str, Any], policy: dict[str, Any]) -> list[str]:
    """Check state changes between two snapshots against the configured transition matrix."""
    errors = []
    matrices = {
        "execution_status": policy["execution_status_transitions"],
        "approval_status": policy["approval_status_transitions"],
        "gate.status": policy["gate_status_transitions"],
    }
    for stage_id, new_state in current.get("stages", {}).items():
        old_state = previous.get("stages", {}).get(stage_id)
        if old_state is None:
            continue  # A newly tracked stage has no prior transition to compare.
        for field, matrix in matrices.items():
            if field == "gate.status":
                pairs = ((f"entry_gate.{stage_id}", old_state["entry_gate"]["status"], new_state["entry_gate"]["status"]),
                         (f"exit_gate.{stage_id}", old_state["exit_gate"]["status"], new_state["exit_gate"]["status"]))
            else:
                pairs = ((f"{stage_id}.{field}", old_state[field], new_state[field]),)
            for label, before, after in pairs:
                if before != after and after not in matrix.get(before, []):
                    errors.append(f"{label}: transition {before} -> {after} is not allowed")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("state", nargs="?", default=str(ROOT / "examples/workflow-state.example.yaml"))
    parser.add_argument("--previous-state", help="previous snapshot; enables transition validation")
    args = parser.parse_args()
    try:
        data = load_yaml(Path(args.state))
        schema = json.loads((ROOT / "schemas/workflow-state.schema.json").read_text(encoding="utf-8"))
        workflow = load_yaml(ROOT / "config/workflow.yaml")["workflow"]
        transition_policy = load_yaml(ROOT / "config/state-transitions.yaml")
    except Exception as exc:
        print(f"[FAIL] Unable to load input/config: {exc}"); return 2
    errors = sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: list(map(str, e.path)))
    if errors:
        for e in errors: print(f"[FAIL] schema {'.'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}")
        return 1
    semantic = semantic_errors(data, workflow)
    if args.previous_state:
        try:
            previous = load_yaml(Path(args.previous_state))
            previous_errors = list(Draft202012Validator(schema).iter_errors(previous))
            if previous_errors:
                for e in previous_errors:
                    print(f"[FAIL] previous-state schema {'.'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}")
                return 1
            semantic.extend(transition_errors(previous, data, transition_policy))
        except Exception as exc:
            print(f"[FAIL] Unable to load previous state: {exc}"); return 2
    if semantic:
        for error in semantic: print(f"[FAIL] semantic: {error}")
        return 1
    print(f"[PASS] {args.state}: schema and workflow semantics are valid"); return 0

if __name__ == "__main__": sys.exit(main())
