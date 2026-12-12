#!/usr/bin/env python3
"""Safely publish canonical FAES Skills to Cursor, Codex and Claude Code."""
from __future__ import annotations
import argparse
import difflib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import TextIO
import yaml

ROOT = Path(__file__).resolve().parents[1]
MARKER = "faes_managed: true"


def load_config(root: Path = ROOT) -> dict:
    return yaml.safe_load((root / "config/adapters.yaml").read_text(encoding="utf-8"))


def discover_skills(root: Path, canonical_rel: str) -> list[Path]:
    canonical = root / canonical_rel
    if not canonical.exists():
        return []
    return sorted(p for p in canonical.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())


def sync_skills(project_root: Path, target: str = "all", apply: bool = False,
                root: Path = ROOT, out: TextIO = sys.stdout, diff: bool = False,
                report: Path | None = None) -> int:
    cfg = load_config(root)
    targets = cfg["targets"] if target == "all" else {target: cfg["targets"][target]}
    skills = discover_skills(root, cfg["canonical_skill_dir"])
    project_root = project_root.resolve()
    records: list[dict] = []
    plans: list[tuple[Path, Path, str]] = []
    conflicts = False

    if not skills:
        print("[INFO] No canonical Skills found.", file=out)

    # Preflight every source and destination before writing anything. This avoids
    # partial publication when a later adapter/skill contains a conflict.
    for adapter, rel in targets.items():
        for skill in skills:
            src = (skill / "SKILL.md").resolve()
            dest = project_root / rel / skill.name / "SKILL.md"
            resolved_dest = dest.resolve()
            content = src.read_text(encoding="utf-8")
            record = {"adapter": adapter, "skill": skill.name, "source": str(src),
                      "target": str(dest), "status": "pending"}
            if not resolved_dest.is_relative_to(project_root) or resolved_dest == project_root:
                record["status"] = "unsafe_target_path"
                print(f"[CONFLICT] {dest}: target escapes project root", file=out)
                conflicts = True
            elif MARKER not in content:
                record["status"] = "invalid_source_marker"
                print(f"[CONFLICT] {src}: missing FAES marker", file=out)
                conflicts = True
            elif dest.exists() and not dest.is_file():
                record["status"] = "invalid_target_type"
                print(f"[CONFLICT] {dest}: target exists and is not a regular file", file=out)
                conflicts = True
            elif dest.exists():
                old = dest.read_text(encoding="utf-8", errors="replace")
                if MARKER not in old:
                    record["status"] = "unmanaged_conflict"
                    print(f"[CONFLICT] {dest}: unmanaged file; refusing overwrite", file=out)
                    conflicts = True
                elif old == content:
                    record["status"] = "unchanged"
                    print(f"[UNCHANGED] {dest}", file=out)
                else:
                    record["status"] = "updated"
                    if diff:
                        print("".join(difflib.unified_diff(old.splitlines(True), content.splitlines(True),
                              fromfile=str(dest), tofile=str(src))), file=out, end="")
                    print(f"[{'WRITE' if apply else 'WOULD UPDATE'}] {dest}", file=out)
                    plans.append((src, dest, "updated"))
            else:
                record["status"] = "created"
                print(f"[{'WRITE' if apply else 'WOULD CREATE'}] {dest}", file=out)
                plans.append((src, dest, "created"))
            records.append(record)

    if conflicts:
        print("[ABORT] Preflight found conflicts; no files were modified.", file=out)
        if report:
            report_path = report.resolve()
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(json.dumps({"apply": apply, "aborted": True, "records": records},
                                              ensure_ascii=False, indent=2), encoding="utf-8")
        return 1

    backup_root: Path | None = None
    if apply and plans:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        backup_root = project_root / ".faes" / "backups" / stamp

    if apply:
        for src, dest, action in plans:
            record = next(r for r in records if r["target"] == str(dest))
            if action == "updated" and backup_root is not None:
                backup = backup_root / "files" / dest.relative_to(project_root)
                backup.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(dest, backup)
                record["backup"] = str(backup)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
            record["status"] = "written_" + action
            print(f"[WRITE] {dest}", file=out)

    if apply and backup_root is not None:
        backup_root.mkdir(parents=True, exist_ok=True)
        manifest = {"created_at": datetime.now(timezone.utc).isoformat(), "records": records}
        (backup_root / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[BACKUP] {backup_root}", file=out)
    if not apply:
        print("[DRY-RUN] No files modified; use --apply to publish.", file=out)
    if report:
        report_path = report.resolve()
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps({"apply": apply, "aborted": False, "records": records},
                                          ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[REPORT] {report_path}", file=out)
    return 0


def rollback(project_root: Path, backup: Path, out: TextIO = sys.stdout) -> int:
    manifest_path = backup / "manifest.json"
    if not manifest_path.is_file():
        print(f"[ERROR] Backup manifest not found: {manifest_path}", file=out)
        return 2
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        records = manifest["records"]
        project_root = project_root.resolve()
        backup_root = backup.resolve()
        # Validate every path before changing anything: a malformed manifest must
        # never be able to delete or overwrite files outside the project/backup.
        for rec in records:
            status = rec.get("status", "")
            if not status.startswith("written_"):
                continue
            dest = Path(rec["target"]).resolve()
            if not dest.is_relative_to(project_root) or dest == project_root:
                raise ValueError(f"rollback target escapes project root: {dest}")
            if dest.exists() and not dest.is_file():
                raise ValueError(f"rollback target is not a regular file: {dest}")
            if status == "written_updated":
                backup_file = Path(rec["backup"]).resolve()
                if not backup_file.is_relative_to(backup_root) or not backup_file.is_file():
                    raise ValueError(f"missing or unsafe backup file for {dest}")
            elif status != "written_created":
                raise ValueError(f"unknown rollback status: {status}")
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"[ERROR] Invalid or unsafe backup manifest: {exc}", file=out)
        return 2

    for rec in reversed(records):
        status = rec["status"]
        if not status.startswith("written_"):
            continue
        dest = Path(rec["target"]).resolve()
        if status == "written_created":
            if dest.exists():
                if not dest.is_file():
                    print(f"[ERROR] Rollback target is not a file: {dest}", file=out)
                    return 2
                dest.unlink()
                print(f"[ROLLBACK] removed {dest}", file=out)
        elif status == "written_updated":
            backup_file = Path(rec["backup"]).resolve()
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(backup_file, dest)
            print(f"[ROLLBACK] restored {dest}", file=out)
    return 0


def main() -> int:
    cfg = load_config()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=["all", *cfg["targets"]], default="all")
    parser.add_argument("--apply", action="store_true", help="write changes; default is dry-run")
    parser.add_argument("--project-root", default=".")
    parser.add_argument("--diff", action="store_true", help="show unified diff for managed updates")
    parser.add_argument("--report", help="write a JSON execution report")
    parser.add_argument("--rollback", help="restore/remove files from a backup directory")
    args = parser.parse_args()
    project = Path(args.project_root).resolve()
    if args.rollback:
        return rollback(project, Path(args.rollback).resolve())
    return sync_skills(project, args.target, args.apply, ROOT, diff=args.diff,
                       report=Path(args.report) if args.report else None)

if __name__ == "__main__":
    sys.exit(main())
