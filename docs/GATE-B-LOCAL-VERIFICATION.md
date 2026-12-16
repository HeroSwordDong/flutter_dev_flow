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

## Unreleased 本地验证

验证日期：2026-12-15。此记录覆盖 0.6.0 提交后的工作区改动，尚未发布为新版本。

| 项目 | 结果 | 说明 |
|---|---|---|
| `.venv/bin/pytest -q` | PASS | 44 项测试通过 |
| `.venv/bin/python -m pytest -q` | PASS | 44 项测试通过 |
| Workflow template validation | PASS | `development-flow` 初始状态通过 Schema 与语义校验 |
| Adapter contract validation | PASS | Cursor / Codex / Claude Code 配置契约有效 |
| Full-package Skill sync dry-run | PASS | 6 个 Skill 共 40 个文件预览到 3 个适配器目录，共 120 个目标；没有写入 |
| Full-package apply and rollback | PASS | 临时项目中 120 个目标文件与源包哈希一致；回滚后全部移除 |
| Skill contracts and Evals manifests | PASS | 6 份 Contract 符合 Schema；41 个 Eval 用例 ID 唯一且含评分规则 |
| `development-flow` Codex CLI Skill Evals | PASS | 7/7 用例通过；运行证据见 `evals/development-flow/eval-results-0.1.0.md` |
| `project-discovery` Codex CLI Skill Evals | PASS | 6/6 用例通过；运行证据见 `evals/project-discovery/eval-results-0.1.0.md` |
| `requirement-analysis` Codex CLI Skill Evals | PASS | 7/7 用例通过；运行证据见 `evals/requirement-analysis/eval-results-0.1.0.md` |
| `technical-design` Codex CLI Skill Evals | PASS | 7/7 用例通过；运行证据见 `evals/technical-design/eval-results-0.1.0.md` |
| `task-planning` Codex CLI Skill Evals | PASS | 7/7 用例通过；运行证据见 `evals/task-planning/eval-results-0.1.0.md` |
| `implementation` Codex CLI Skill Evals | PASS | 7/7 用例通过；运行证据见 `evals/implementation/eval-results-0.1.0.md` |
| `flutter-page-development` 当前模型 Skill Evals | PASS | 2026-12-15 用当前会话模型在只读临时夹具上评估。澄清后 7 个用例全部重跑通过，夹具页面文件未改。见 `evals/flutter-page-development/eval-results-0.1.0.md`。同日 Codex CLI 因用量限制未能开跑。 |
| 同步安全与恢复 | PASS | 2026-12-15 在临时项目中执行：无 `faes_managed: true` 的同名文件导致发布退出 1，原文件哈希不变，且没有写入其他 Skill。dry-run 前后文件哈希一致。apply 后备份目录含 `manifest.json`，Cursor 目标写出 45 个文件；rollback 后这些文件为 0。缺失 manifest、非法 manifest、缺失备份文件均退出 2，目标文件哈希不变。此记录不把 `docs/GATE-B-ACCEPTANCE.md` 的总验收改为 `passed`。 |
| Push CI | PASS | 提交 `459570e` 的 [FAES CI run 49561185229](https://github.com/HeroSwordDong/flutter_dev_flow/actions/runs/49561185229)；Python 3.10、3.11、3.12 全部成功。 |
| CI 失败阻断与恢复 | PASS | 分支 `ci-block-probe` 提交 `151ba4f` 故意让验收测试失败，[run 49561471465](https://github.com/HeroSwordDong/flutter_dev_flow/actions/runs/49561471465) 结论为 failure。恢复断言的提交 `2a16854` 在 [run 49561797973](https://github.com/HeroSwordDong/flutter_dev_flow/actions/runs/49561797973) 成功。该分支仍留在远程，没有并入 `main`。本环境没有 `gh` 命令，未能创建 Pull Request。 |

| GitHub Actions 远程矩阵 | PASS | 提交 `ae60810` 的 [FAES CI run #2](https://github.com/HeroSwordDong/flutter_dev_flow/actions/runs/49520765064)；Python 3.10、3.11、3.12 三个任务全部成功。首次运行暴露 pip 缓存路径配置问题，已修复。|

Cursor / Claude Code 的原生发现与执行仍待外部验收。当时的六项基础 Skill 本地里程碑及首次远程 CI 已完成。用户指定公开仓库 `HeroSwordDong/flutter_dev_flow`，并于 2026-12-15 明确授权公开推送。

## 2026-12-16 全量本地复核

23 个 canonical Skill 都已有本地包。下表是当天重新执行的命令，不把 `docs/GATE-B-ACCEPTANCE.md` 的总验收改为 `passed`。

| 项目 | 结果 | 说明 |
|---|---|---|
| `.venv/bin/pytest -q` | PASS | 44 项测试通过 |
| `.venv/bin/python -m pytest -q` | PASS | 44 项测试通过 |
| `.venv/bin/python scripts/validate_workflow.py` | PASS | 示例状态的 Schema 与工作流语义有效 |
| `.venv/bin/python scripts/validate_adapters.py` | PASS | Cursor / Codex / Claude Code Adapter 契约有效 |
| Full-package Skill sync dry-run | PASS | 23 个 Skill、126 个包文件，预览 378 个适配器目标。dry-run 前后临时项目文件哈希一致。 |
| Unmanaged 同名文件 | PASS | `.cursor/skills/development-flow/SKILL.md` 无 `faes_managed: true` 时发布退出 1。该文件哈希不变，且没有写出其他 Skill。 |
| Full-package apply | PASS | 临时项目写出 378 个文件，三个适配器各 126 个，与源包哈希一致。备份目录含一份 `manifest.json`。 |
| Rollback | PASS | 回滚后三个适配器目录中的文件为 0。 |
| 异常回滚关闭 | PASS | 缺失 manifest、非法 manifest、缺失备份文件均退出 2。预先放入的目标文件哈希不变。 |
| 最新 Push CI | PASS | 提交 `0b35aa6` 的 [FAES CI run 49693536619](https://github.com/HeroSwordDong/flutter_dev_flow/actions/runs/49693536619)。本环境没有 `gh`，Pull Request 检查仍未创建。 |

Codex CLI 0.166.0 的用量限制到 2027-01-12 02:00，原生发现未复测。Cursor 与 Claude Code 的原生发现与执行仍待外部验收。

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

本记录证明上述本地命令和测试覆盖范围内通过，也记录了已经发生的 Push CI。Gate B 总体验收仍为 `pending_external`。Cursor、Codex、Claude Code 的原生发现与执行、Pull Request 检查，以及 Gate A RC3 冻结，仍待外部完成。
