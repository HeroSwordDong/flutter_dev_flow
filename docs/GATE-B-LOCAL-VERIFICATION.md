# Gate B 本地自动化验证记录

历史记录：0.5.0（见下文）；当前验证记录：0.6.0

验证范围：本仓库内的 Python 校验器、Skill 同步器、适配器契约与自动化测试。
不覆盖：GitHub Actions 远程运行、Cursor / Codex / Claude Code 真实运行时发现与执行。

## 0.6.0 当前本地验证

验证日期：2026-12-13（本地工作区）

所有 Python 命令均通过 `.venv/bin/` 调用，避免依赖当前 shell 是否已激活虚拟环境。

| 项目 | 结果 | 说明 |
|---|---|---|
| `.venv/bin/pytest -q` | PASS | 31 项测试通过 |
| `.venv/bin/python -m pytest -q` | PASS | 31 项测试通过 |
| `.venv/bin/python scripts/validate_workflow.py` | PASS | 示例状态的 Schema 与工作流语义有效 |
| `.venv/bin/python scripts/validate_adapters.py` | PASS | Cursor / Codex / Claude Code Adapter 契约有效 |
| Skill sync dry-run | PASS | 未发现 canonical Skill；未修改文件 |
| Schema 副本一致性 | PASS | `schemas/` 和 `specs/` 的三个 Schema 文件名及内容一致 |

此记录不覆盖 GitHub Actions 远程运行、Cursor / Codex / Claude Code 真实运行时发现与执行，也不代表 Gate B 总体验收通过。

## 0.5.0 历史记录

以下结果是 0.5.0 时的历史验证，不能代替当前版本实测。

### 验证命令

```bash
pytest -q
python -m pytest -q
python scripts/validate_workflow.py
python scripts/validate_adapters.py
python scripts/sync_skills.py --target all --project-root . --report /tmp/faes-sync-report.json
```

### 0.5.0 验证结果

| 项目 | 结果 | 说明 |
|---|---|---|
| `pytest -q` | PASS | 21 项测试通过 |
| `python -m pytest -q` | PASS | 21 项测试通过 |
| Workflow Schema + 语义校验 | PASS | 示例状态合法 |
| Adapter 契约校验 | PASS | Cursor / Codex / Claude Code 目录映射有效 |
| Skill sync dry-run | PASS | 无 canonical Skill 时只输出提示，不写入目标目录 |
| ZIP 完整性 | PASS | 打包后执行归档列表与 CRC 检查 |

## 新增安全回归覆盖

- 任一适配器存在 unmanaged 同名文件时，整个发布预检中止，其他适配器也不会被部分写入。
- 目标目录符号链接指向项目根目录之外时，发布被拒绝。
- 回滚 manifest 中任一目标路径或备份文件异常时，执行前整体拒绝。
- 回滚目标出现目录等非普通文件时，预检失败，其他目标不会先被删除。

## 结论

本记录仅证明上述本地命令和测试覆盖范围内通过。Gate B 总体验收仍为 `pending_external`，直到 GitHub Actions 远程运行和三个工具的真实运行时证据补齐。
