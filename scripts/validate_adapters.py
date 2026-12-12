#!/usr/bin/env python3
"""Validate adapter configuration and expected tool directory contracts."""
from pathlib import Path
import sys
import yaml
ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"cursor": ".cursor/skills", "codex": ".agents/skills", "claude_code": ".claude/skills"}

def validate(root: Path = ROOT) -> list[str]:
    cfg = yaml.safe_load((root / "config/adapters.yaml").read_text(encoding="utf-8"))
    errors = []
    if cfg.get("canonical_skill_dir") != "skills":
        errors.append("canonical_skill_dir must be 'skills'")
    targets = cfg.get("targets", {})
    if targets != EXPECTED:
        errors.append(f"targets must match supported adapter contract: {EXPECTED}")
    if cfg.get("sync", {}).get("default_mode") != "dry_run":
        errors.append("sync.default_mode must be dry_run")
    if cfg.get("sync", {}).get("overwrite_unmanaged_files") is not False:
        errors.append("unmanaged target files must never be overwritten")
    if cfg.get("sync", {}).get("require_faes_marker_for_overwrite") is not True:
        errors.append("FAES marker must be required for overwrite")
    return errors

if __name__ == "__main__":
    problems = validate()
    if problems:
        for p in problems: print(f"[FAIL] {p}")
        sys.exit(1)
    print("[PASS] Cursor, Codex and Claude Code adapter contracts are valid")
