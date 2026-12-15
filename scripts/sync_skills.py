#!/usr/bin/env python3
"""Safely publish canonical FAES Skills to Cursor, Codex and Claude Code."""
from __future__ import annotations
import argparse
import difflib
import hashlib
import json
import os
import shutil
import sys
import tempfile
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
    resolved_canonical = canonical.resolve()
    if not resolved_canonical.is_relative_to(root.resolve()):
        raise ValueError(f"canonical Skill directory escapes repository root: {canonical}")
    return sorted(p for p in canonical.iterdir()
                  if p.is_dir() and not p.is_symlink() and (p / "SKILL.md").is_file())


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _source_files(skill: Path) -> list[Path]:
    """Return regular files in a Skill package; reject symlinks and special files."""
    skill_root = skill.resolve()
    files = []
    for path in sorted(skill.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"symlink is not allowed in canonical Skill package: {path}")
        if path.is_dir():
            continue
        if not path.is_file() or not path.resolve().is_relative_to(skill_root):
            raise ValueError(f"non-regular or out-of-package source: {path}")
        files.append(path.resolve())
    if not any(path.relative_to(skill_root).as_posix() == "SKILL.md" for path in files):
        raise ValueError(f"canonical Skill package has no SKILL.md: {skill}")
    return files


def _atomic_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def _atomic_copy(source: Path, target: Path, overwrite: bool,
                 expected_sha256: str | None = None) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{target.name}.", dir=target.parent)
    os.close(fd)
    try:
        shutil.copy2(source, temp_name)
        if expected_sha256 and _sha256(Path(temp_name)) != expected_sha256:
            raise RuntimeError(f"source changed during copy: {source}")
        if overwrite:
            os.replace(temp_name, target)
        else:
            # A hard link gives create operations no-overwrite semantics if a
            # destination appears after preflight.
            os.link(temp_name, target)
            os.unlink(temp_name)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def sync_skills(project_root: Path, target: str = "all", apply: bool = False,
                root: Path = ROOT, out: TextIO = sys.stdout, diff: bool = False,
                report: Path | None = None) -> int:
    cfg = load_config(root)
    targets = cfg["targets"] if target == "all" else {target: cfg["targets"][target]}
    try:
        skills = discover_skills(root, cfg["canonical_skill_dir"])
    except ValueError as exc:
        print(f"[CONFLICT] {exc}", file=out)
        return 1
    project_root = project_root.resolve()
    records: list[dict] = []
    plans: list[tuple[Path, Path, str, dict]] = []
    conflicts = False

    if not skills:
        print("[INFO] No canonical Skills found.", file=out)

    # Preflight every package file and destination before writing anything.
    for adapter, rel in targets.items():
        for skill in skills:
            try:
                package_files = _source_files(skill)
                skill_md = skill / "SKILL.md"
                if MARKER not in skill_md.read_text(encoding="utf-8"):
                    raise ValueError(f"missing FAES marker in {skill_md}")
            except (OSError, UnicodeError, ValueError) as exc:
                records.append({"adapter": adapter, "skill": skill.name,
                                "source": str(skill), "target": str(project_root / rel / skill.name),
                                "status": "invalid_source_package", "error": str(exc)})
                print(f"[CONFLICT] {exc}", file=out)
                conflicts = True
                continue

            lexical_skill_target = project_root / rel / skill.name
            resolved_skill_target = lexical_skill_target.resolve()
            skill_record = {"adapter": adapter, "skill": skill.name,
                            "source": str(skill), "target": str(resolved_skill_target)}
            if (not resolved_skill_target.is_relative_to(project_root)
                    or resolved_skill_target == project_root):
                records.append({**skill_record, "status": "unsafe_target_path"})
                print(f"[CONFLICT] {lexical_skill_target}: target escapes project root", file=out)
                conflicts = True
                continue
            if any(parent.is_symlink() for parent in (lexical_skill_target, *lexical_skill_target.parents)
                   if parent != project_root and parent.is_relative_to(project_root)):
                records.append({**skill_record, "status": "unsafe_target_symlink"})
                print(f"[CONFLICT] {lexical_skill_target}: symlink in target path", file=out)
                conflicts = True
                continue

            target_skill_md = resolved_skill_target / "SKILL.md"
            managed_target = False
            if resolved_skill_target.exists():
                if not resolved_skill_target.is_dir():
                    records.append({**skill_record, "status": "invalid_target_type"})
                    print(f"[CONFLICT] {resolved_skill_target}: Skill target is not a directory", file=out)
                    conflicts = True
                    continue
                if target_skill_md.is_symlink():
                    records.append({**skill_record, "status": "unsafe_target_symlink"})
                    print(f"[CONFLICT] {target_skill_md}: symlink target is not allowed", file=out)
                    conflicts = True
                    continue
                if target_skill_md.is_file():
                    try:
                        managed_target = MARKER in target_skill_md.read_text(encoding="utf-8")
                    except (OSError, UnicodeError):
                        managed_target = False
                    if not managed_target:
                        records.append({**skill_record, "status": "unmanaged_conflict"})
                        print(f"[CONFLICT] {target_skill_md}: unmanaged file; refusing package overwrite", file=out)
                        conflicts = True
                        continue
                elif any(path.is_file() or path.is_symlink()
                         for path in resolved_skill_target.rglob("*")):
                    records.append({**skill_record, "status": "unmanaged_conflict"})
                    print(f"[CONFLICT] {resolved_skill_target}: non-empty directory without managed SKILL.md", file=out)
                    conflicts = True
                    continue

            for src in package_files:
                relative = src.relative_to(skill.resolve())
                lexical_dest = lexical_skill_target / relative
                dest = (resolved_skill_target / relative).resolve()
                record = {**skill_record, "source": str(src), "target": str(dest),
                          "package_path": relative.as_posix(), "sha256": _sha256(src)}
                if dest.is_file():
                    record["target_sha256"] = _sha256(dest)
                if not dest.is_relative_to(project_root) or dest == project_root:
                    record["status"] = "unsafe_target_path"
                    print(f"[CONFLICT] {lexical_dest}: target escapes project root", file=out)
                    conflicts = True
                elif any(parent.is_symlink() for parent in (lexical_dest, *lexical_dest.parents)
                         if parent != project_root and parent.is_relative_to(project_root)):
                    record["status"] = "unsafe_target_symlink"
                    print(f"[CONFLICT] {lexical_dest}: symlink in target path", file=out)
                    conflicts = True
                elif any(parent.exists() and not parent.is_dir()
                         for parent in lexical_dest.parents
                         if parent != project_root and parent.is_relative_to(project_root)):
                    record["status"] = "invalid_target_parent"
                    print(f"[CONFLICT] {lexical_dest}: target parent is not a directory", file=out)
                    conflicts = True
                elif dest.exists() and (dest.is_symlink() or not dest.is_file()):
                    record["status"] = "invalid_target_type"
                    print(f"[CONFLICT] {dest}: target exists and is not a regular file", file=out)
                    conflicts = True
                elif dest.exists() and not managed_target:
                    record["status"] = "unmanaged_conflict"
                    print(f"[CONFLICT] {dest}: unmanaged file; refusing overwrite", file=out)
                    conflicts = True
                elif dest.exists() and _sha256(src) == _sha256(dest):
                    record["status"] = "unchanged"
                    print(f"[UNCHANGED] {dest}", file=out)
                elif dest.exists():
                    record["status"] = "updated"
                    if diff:
                        try:
                            old = dest.read_text(encoding="utf-8")
                            new = src.read_text(encoding="utf-8")
                            print("".join(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                  fromfile=str(dest), tofile=str(src))), file=out, end="")
                        except UnicodeError:
                            pass
                    print(f"[{'PLAN UPDATE' if apply else 'WOULD UPDATE'}] {dest}", file=out)
                    plans.append((src, dest, "updated", record))
                else:
                    record["status"] = "created"
                    print(f"[{'PLAN CREATE' if apply else 'WOULD CREATE'}] {dest}", file=out)
                    plans.append((src, dest, "created", record))
                records.append(record)

    if conflicts:
        print("[ABORT] Preflight found conflicts; no files were modified.", file=out)
        if report:
            report_path = report.resolve()
            _atomic_json(report_path, {"apply": apply, "aborted": True, "records": records})
        return 1

    backup_root: Path | None = None
    if apply and plans:
        backup_base = project_root / ".faes" / "backups"
        resolved_backup_base = backup_base.resolve()
        if (not resolved_backup_base.is_relative_to(project_root)
                or any(parent.is_symlink() for parent in (backup_base, *backup_base.parents)
                       if parent != project_root and parent.is_relative_to(project_root))):
            print(f"[CONFLICT] {backup_base}: backup path escapes project root or contains a symlink", file=out)
            return 1
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        backup_root = resolved_backup_base / stamp

    if apply and plans:
        assert backup_root is not None
        try:
            for src, dest, action, record in plans:
                if action == "updated":
                    backup = backup_root / "files" / dest.relative_to(project_root)
                    backup.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(dest, backup)
                    record["backup"] = str(backup)
                    record["backup_sha256"] = _sha256(backup)
                    if record["backup_sha256"] != record["target_sha256"]:
                        raise RuntimeError(f"target changed after preflight: {dest}")
                record["status"] = "planned_" + action

            backup_root.mkdir(parents=True, exist_ok=True)
            manifest_path = backup_root / "manifest.json"
            manifest = {"created_at": datetime.now(timezone.utc).isoformat(), "records": records}
            _atomic_json(manifest_path, manifest)
            for src, dest, action, record in plans:
                record["status"] = "written_" + action
                _atomic_json(manifest_path, manifest)
                if action == "updated" and _sha256(dest) != record["backup_sha256"]:
                    raise RuntimeError(f"target changed after preflight: {dest}")
                _atomic_copy(src, dest, overwrite=action == "updated",
                             expected_sha256=record["sha256"])
                print(f"[WRITE] {dest}", file=out)
            _atomic_json(manifest_path, manifest)
            print(f"[BACKUP] {backup_root}", file=out)
        except Exception as exc:
            print(f"[ERROR] Skill package publish failed: {exc}", file=out)
            rollback_result = rollback(project_root, backup_root, out)
            if rollback_result:
                print(f"[RECOVERY REQUIRED] Review backup manifest: {backup_root / 'manifest.json'}", file=out)
            return 2
    if not apply:
        print("[DRY-RUN] No files modified; use --apply to publish.", file=out)
    if report:
        report_path = report.resolve()
        report_path.parent.mkdir(parents=True, exist_ok=True)
        _atomic_json(report_path, {"apply": apply, "aborted": False, "records": records})
        print(f"[REPORT] {report_path}", file=out)
    return 0


def rollback(project_root: Path, backup: Path, out: TextIO = sys.stdout) -> int:
    manifest_path = backup / "manifest.json"
    if manifest_path.is_symlink():
        print(f"[ERROR] Backup manifest must not be a symlink: {manifest_path}", file=out)
        return 2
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
            raw_dest = Path(rec["target"])
            if any(parent.is_symlink() for parent in (raw_dest, *raw_dest.parents)
                   if parent != project_root and parent.is_relative_to(project_root)):
                raise ValueError(f"rollback target path contains a symlink: {raw_dest}")
            dest = raw_dest.resolve()
            if not dest.is_relative_to(project_root) or dest == project_root:
                raise ValueError(f"rollback target escapes project root: {dest}")
            if dest.exists() and not dest.is_file():
                raise ValueError(f"rollback target is not a regular file: {dest}")
            if status == "written_updated":
                raw_backup = Path(rec["backup"])
                if any(parent.is_symlink() for parent in (raw_backup, *raw_backup.parents)
                       if parent != backup_root and parent.is_relative_to(backup_root)):
                    raise ValueError(f"rollback backup path contains a symlink: {raw_backup}")
                backup_file = raw_backup.resolve()
                if not backup_file.is_relative_to(backup_root) or not backup_file.is_file():
                    raise ValueError(f"missing or unsafe backup file for {dest}")
            elif status != "written_created":
                raise ValueError(f"unknown rollback status: {status}")
            if dest.is_file() and rec.get("sha256"):
                current_hash = _sha256(dest)
                expected = {rec["sha256"]}
                if rec.get("backup_sha256"):
                    expected.add(rec["backup_sha256"])
                if current_hash not in expected:
                    raise ValueError(f"rollback target changed after publication: {dest}")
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
            _atomic_copy(backup_file, dest, overwrite=True,
                         expected_sha256=rec.get("backup_sha256"))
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
