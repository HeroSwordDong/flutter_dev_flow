# FAES — Flutter AI Engineering System

Gate B repository scaffold · 0.6.0

本仓库建立 FAES 独立研发体系的基础设施，23 个 Skill 正逐项建设。前 6 个基础 Skill，以及 `flutter-page-development`、`code-review`、`quality-assurance`、`testing-acceptance`、`release-delivery`、`figma-to-flutter`、`flutter-widget-development`、`flutter-navigation`、`flutter-state-management`、`flutter-theming`、`flutter-localization`、`flutter-accessibility`、`api-client`、`dependency-change`、`bugfix`、`architecture-change`，已有本地包与当前模型运行时评估。`skills/` 是 Skill 唯一事实来源；Cursor、Codex、Claude Code 通过适配器发布。

## 目录
- `specs/`：Gate A 规范包中的 Schema 副本，供仓库内查阅和验收
- `schemas/`：校验器和测试实际读取的 Schema
- `config/`：八阶段流程、适配器与状态转换策略
- `templates/`：需求分析、技术设计、任务规划、Review/QA、测试报告模板
- `skills/`：Skill 唯一源
- `adapters/`：工具适配说明
- `scripts/`：工作流校验、适配器校验与 Skill 同步
- `evals/`：Skill 评测用例
- `tests/`：基础设施自动化测试
- `docs/GATE-B-ACCEPTANCE.md`：Gate B 最终验收清单与外部环境验证记录
- `.github/workflows/faes-ci.yml`：GitHub Actions 持续集成

Gate A RC3 尚未正式冻结。正式冻结前，`specs/` 保留规范包副本，`schemas/` 是本仓库校验器使用的运行副本；自动化测试会检查两处 Schema 文件名和内容一致。冻结后的权威来源及版本兼容关系须在 Gate A 最终审查时确认。

## 环境初始化
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

## 本地校验
```bash
python scripts/validate_workflow.py
python scripts/validate_adapters.py
python -m pytest -q
pytest -q
```

工作流状态支持 Schema、跨字段语义及前后快照状态转换校验：
```bash
python scripts/validate_workflow.py path/to/current-state.yaml \
  --previous-state path/to/previous-state.yaml
```

## Skill 同步
默认 dry-run，不修改目标项目：
```bash
python scripts/sync_skills.py --target all --project-root /path/to/project --diff \
  --report /tmp/faes-sync-report.json
```
确认预览后显式发布：
```bash
python scripts/sync_skills.py --target all --project-root /path/to/project --apply \
  --diff --report /tmp/faes-sync-report.json
```

发布时会在目标项目 `.faes/backups/<UTC时间戳>/` 保存被更新文件的原始副本和 `manifest.json`。如需回滚，使用对应备份目录：
```bash
python scripts/sync_skills.py --project-root /path/to/project \
  --rollback /path/to/project/.faes/backups/<UTC时间戳>
```

安全约束：
- `skills/` 是唯一 canonical source。
- 仅发布带 `faes_managed: true` 标记的 Skill。
- 目标文件不带 FAES 标记时拒绝覆盖。
- 默认 dry-run；只有显式 `--apply` 才写入。
- 发布前先对全部 Skill / 适配器执行完整预检；任一冲突或越界路径都会整体中止，不产生部分发布。
- 发布每个 canonical Skill 目录中的全部普通文件，包括嵌套 references、templates 和自包含运行支持文件；拒绝源包中的符号链接。
- 已发布 Skill 目录只有在其 `SKILL.md` 带有 `faes_managed: true` 标记时才允许更新。更新只覆盖 canonical 包中的同路径文件；目标包的额外文件保留，不自动删除。
- 拒绝解析后逃出项目根目录的目标路径（包括指向外部的符号链接）。
- 更新已管理文件前先备份；逐文件发布并记录哈希，发生错误时自动回滚；报告记录每个 Skill 文件对应的适配器与结果。
- 回滚前先验证整份 manifest、所有目标路径和备份文件；验证失败时不执行任何恢复或删除。

## CI
`.github/workflows/faes-ci.yml` 在 Push、Pull Request 和手动触发时执行：依赖安装、工作流校验、适配器契约校验、pytest，以及不写入文件的 Skill 同步预览。

## Gate B 验收

按 `docs/GATE-B-ACCEPTANCE.md` 逐项验收。自动化测试通过不代表 Gate B 已正式通过；必须补齐 GitHub Actions 实际运行和 Cursor、Codex、Claude Code 三种工具的真实运行时证据。

## Gate B 当前边界
本版本具备本地校验、快照转换审计、保守同步、更新备份/回滚、JSON 报告、适配器配置契约测试及 GitHub Actions 工作流。自动化测试不等同于真实 IDE/Agent 运行时验收；仍需在实际 Cursor、Codex、Claude Code 项目中验证 Skill 发现、读取与执行行为。CI 使用 Python 3.10、3.11、3.12 矩阵。Gate A RC3 仍是候选版，须经最终审查后才能正式冻结。


## RC3 contract additions

This release aligns the local repository schemas with FAES Gate A RC3. It adds `skill-contract.schema.json` and `gate-definition.schema.json`, plus workflow approval metadata, waiver evidence and history events. See `docs/GATE-A-RC3-ALIGNMENT.md` for migration notes.
