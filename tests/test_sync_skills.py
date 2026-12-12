from pathlib import Path
from io import StringIO
import yaml
from scripts.sync_skills import rollback, sync_skills

def make_root(tmp_path: Path) -> Path:
    root = tmp_path / "faes"
    (root / "skills" / "demo").mkdir(parents=True)
    (root / "config").mkdir()
    (root / "config" / "adapters.yaml").write_text(yaml.safe_dump({"canonical_skill_dir": "skills", "targets": {"cursor": ".cursor/skills", "codex": ".agents/skills", "claude_code": ".claude/skills"}}))
    (root / "skills" / "demo" / "SKILL.md").write_text("---\nfaes_managed: true\n---\n# Demo\n")
    return root

def test_dry_run_does_not_create_target_files(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    output = StringIO()
    assert sync_skills(project, "cursor", False, root, output) == 0
    assert "WOULD CREATE" in output.getvalue()
    assert not (project / ".cursor").exists()

def test_unmanaged_target_is_never_overwritten(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    target = project / ".cursor/skills/demo/SKILL.md"
    target.parent.mkdir(parents=True); target.write_text("# User-owned skill\n")
    output = StringIO()
    assert sync_skills(project, "cursor", True, root, output) == 1
    assert target.read_text() == "# User-owned skill\n"
    assert "CONFLICT" in output.getvalue()

def test_apply_publishes_managed_skill(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    assert sync_skills(project, "cursor", True, root, StringIO()) == 0
    published = project / ".cursor/skills/demo/SKILL.md"
    assert published.read_text() == (root / "skills/demo/SKILL.md").read_text()

def test_missing_marker_in_canonical_skill_is_skipped(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    (root / "skills/demo/SKILL.md").write_text("# Missing marker\n")
    output = StringIO()
    assert sync_skills(project, "cursor", True, root, output) == 1
    assert not (project / ".cursor").exists()


def test_managed_update_creates_backup_and_can_be_rolled_back(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    target = project / ".cursor/skills/demo/SKILL.md"
    target.parent.mkdir(parents=True)
    target.write_text("---\nfaes_managed: true\n---\n# Old\n")
    assert sync_skills(project, "cursor", True, root, StringIO()) == 0
    assert "# Demo" in target.read_text()
    manifests = list((project / ".faes/backups").glob("*/manifest.json"))
    assert len(manifests) == 1
    assert rollback(project, manifests[0].parent, StringIO()) == 0
    assert target.read_text() == "---\nfaes_managed: true\n---\n# Old\n"


def test_apply_publishes_to_all_three_adapter_directories(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    assert sync_skills(project, "all", True, root, StringIO()) == 0
    for rel in (".cursor/skills", ".agents/skills", ".claude/skills"):
        assert (project / rel / "demo/SKILL.md").is_file()


def test_rollback_rejects_manifest_target_outside_project(tmp_path):
    import json

    project = tmp_path / "project"
    backup = project / ".faes/backups/malicious"
    backup.mkdir(parents=True)
    outside = tmp_path / "important.txt"
    outside.write_text("keep me")
    (backup / "manifest.json").write_text(json.dumps({"records": [{
        "status": "written_created", "target": str(outside)
    }]}))
    output = StringIO()
    assert rollback(project, backup, output) == 2
    assert outside.read_text() == "keep me"
    assert "unsafe" in output.getvalue().lower()


def test_preflight_conflict_prevents_partial_publish_across_adapters(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    # First adapter can be created, but a later adapter contains an unmanaged file.
    conflict = project / ".agents/skills/demo/SKILL.md"
    conflict.parent.mkdir(parents=True)
    conflict.write_text("# User-owned Codex skill\n")
    output = StringIO()
    assert sync_skills(project, "all", True, root, output) == 1
    assert not (project / ".cursor/skills/demo/SKILL.md").exists()
    assert conflict.read_text() == "# User-owned Codex skill\n"
    assert "no files were modified" in output.getvalue().lower()


def test_sync_rejects_symlink_target_escaping_project_root(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    outside = tmp_path / "outside"
    outside.mkdir()
    (project / ".cursor/skills").mkdir(parents=True)
    (project / ".cursor/skills/demo").symlink_to(outside, target_is_directory=True)
    output = StringIO()
    assert sync_skills(project, "cursor", True, root, output) == 1
    assert not (outside / "SKILL.md").exists()
    assert "escapes project root" in output.getvalue()


def test_rollback_prevalidates_all_targets_before_mutating(tmp_path):
    import json

    project = tmp_path / "project"
    backup = project / ".faes/backups/unsafe"
    backup.mkdir(parents=True)
    removable = project / ".cursor/skills/new/SKILL.md"
    removable.parent.mkdir(parents=True)
    removable.write_text("published")
    directory_target = project / ".agents/skills/other/SKILL.md"
    directory_target.mkdir(parents=True)
    # Reverse iteration would remove `removable` before reaching the directory
    # unless the entire manifest is validated first.
    (backup / "manifest.json").write_text(json.dumps({"records": [
        {"status": "written_created", "target": str(directory_target)},
        {"status": "written_created", "target": str(removable)},
    ]}))
    assert rollback(project, backup, StringIO()) == 2
    assert removable.read_text() == "published"
