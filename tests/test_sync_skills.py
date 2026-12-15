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
    output = StringIO()
    assert sync_skills(project, "cursor", True, root, output) == 0
    assert "UNCHANGED" in output.getvalue()
    assert len(list((project / ".faes/backups").glob("*/manifest.json"))) == 1


def test_apply_publishes_nested_skill_package_files(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    reference = root / "skills/demo/references/flow.md"
    reference.parent.mkdir(parents=True)
    reference.write_text("# Flow reference\n")
    template = root / "skills/demo/templates/state.yaml"
    template.parent.mkdir(parents=True)
    template.write_text("schema_version: '1.0.0'\n")

    assert sync_skills(project, "codex", True, root, StringIO()) == 0
    target = project / ".agents/skills/demo"
    assert (target / "SKILL.md").read_text() == (root / "skills/demo/SKILL.md").read_text()
    assert (target / "references/flow.md").read_text() == "# Flow reference\n"
    assert (target / "templates/state.yaml").read_text() == "schema_version: '1.0.0'\n"


def test_nested_package_update_is_backed_up_and_rolled_back(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    source_ref = root / "skills/demo/references/flow.md"
    source_ref.parent.mkdir(parents=True)
    source_ref.write_text("# New flow\n")
    source_new = root / "skills/demo/templates/state.yaml"
    source_new.parent.mkdir(parents=True)
    source_new.write_text("new: true\n")

    target = project / ".cursor/skills/demo"
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text("---\nfaes_managed: true\n---\n# Old skill\n")
    (target / "references").mkdir()
    (target / "references/flow.md").write_text("# Old flow\n")

    assert sync_skills(project, "cursor", True, root, StringIO()) == 0
    assert (target / "references/flow.md").read_text() == "# New flow\n"
    assert (target / "templates/state.yaml").read_text() == "new: true\n"
    manifests = list((project / ".faes/backups").glob("*/manifest.json"))
    assert len(manifests) == 1
    assert rollback(project, manifests[0].parent, StringIO()) == 0
    assert (target / "SKILL.md").read_text() == "---\nfaes_managed: true\n---\n# Old skill\n"
    assert (target / "references/flow.md").read_text() == "# Old flow\n"
    assert not (target / "templates/state.yaml").exists()


def test_source_package_symlink_is_rejected_before_any_publish(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    outside = tmp_path / "outside.md"
    outside.write_text("do not publish\n")
    reference_dir = root / "skills/demo/references"
    reference_dir.mkdir()
    (reference_dir / "external.md").symlink_to(outside)
    output = StringIO()

    assert sync_skills(project, "all", True, root, output) == 1
    assert not (project / ".cursor/skills/demo/SKILL.md").exists()
    assert not (project / ".agents/skills/demo/SKILL.md").exists()
    assert not (project / ".claude/skills/demo/SKILL.md").exists()
    assert outside.read_text() == "do not publish\n"
    assert "symlink is not allowed" in output.getvalue()


def test_rollback_refuses_to_discard_post_publish_target_changes(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    source_ref = root / "skills/demo/references/flow.md"
    source_ref.parent.mkdir(parents=True)
    source_ref.write_text("# Published flow\n")
    assert sync_skills(project, "cursor", True, root, StringIO()) == 0

    target_ref = project / ".cursor/skills/demo/references/flow.md"
    target_ref.write_text("# User edit after publish\n")
    manifest = next((project / ".faes/backups").glob("*/manifest.json"))
    output = StringIO()
    assert rollback(project, manifest.parent, output) == 2
    assert target_ref.read_text() == "# User edit after publish\n"
    assert "changed after publication" in output.getvalue()


def test_apply_preserves_extra_files_in_managed_skill_directory(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    source_ref = root / "skills/demo/references/flow.md"
    source_ref.parent.mkdir(parents=True)
    source_ref.write_text("# Flow\n")
    target = project / ".cursor/skills/demo"
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text((root / "skills/demo/SKILL.md").read_text())
    (target / "user-notes.md").write_text("keep this user file\n")

    assert sync_skills(project, "cursor", True, root, StringIO()) == 0
    assert (target / "references/flow.md").read_text() == "# Flow\n"
    assert (target / "user-notes.md").read_text() == "keep this user file\n"


def test_apply_rejects_backup_symlink_escaping_project(tmp_path):
    root, project = make_root(tmp_path), tmp_path / "project"
    outside = tmp_path / "outside-backups"
    outside.mkdir()
    (project / ".faes").mkdir(parents=True)
    (project / ".faes/backups").symlink_to(outside, target_is_directory=True)
    output = StringIO()

    assert sync_skills(project, "cursor", True, root, output) == 1
    assert not (project / ".cursor/skills/demo/SKILL.md").exists()
    assert list(outside.iterdir()) == []
    assert "backup path escapes" in output.getvalue()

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
