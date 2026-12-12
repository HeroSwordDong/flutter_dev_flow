# FAES Gate B 验收清单

适用仓库版本：0.6.0

验收对象：FAES 独立仓库基础设施（不含 23 个正式 Skill）

## 1. 验收结论规则

Gate B 只有在本地自动化、CI 实际运行、同步安全验证和三种 Agent 工具真实运行时验证均完成后，才能标记为 `passed`。本文件中的 `pending_external` 不得由 AI 或脚本自动改成 `passed`；必须由执行人提供实际环境验证证据。

## 2. 自动化验收

| ID | 验收项 | 验收方式 | 当前状态 |
|---|---|---|---|
| B-A01 | 工作流 Schema 校验 | `python scripts/validate_workflow.py` | passed_local |
| B-A02 | 工作流语义校验 | 阶段依赖、Gate、审批、阻塞条件测试 | passed_local |
| B-A03 | 状态转换校验 | 使用前后快照执行 `--previous-state` | passed_local |
| B-A04 | 适配器配置契约 | `python scripts/validate_adapters.py` | passed_local |
| B-A05 | Skill 同步 dry-run 无副作用 | pytest | passed_local |
| B-A06 | unmanaged 文件冲突保护 | pytest | passed_local |
| B-A07 | managed Skill 更新前备份 | pytest | passed_local |
| B-A08 | 回滚恢复更新文件 / 删除新建文件 | pytest | passed_local |
| B-A09 | pytest 两种入口均可运行 | `pytest -q` 与 `python -m pytest -q` | passed_local |
| B-A10 | GitHub Actions 工作流文件存在且包含必要步骤 | 静态检查由自动化测试覆盖；GitHub Actions 实际运行待外部验证 | pending_external |
| B-A11 | `schemas/` 与 `specs/` 中的 Schema 副本一致 | pytest 文件名及字节内容比较 | passed_local |

本地验证记录：`docs/GATE-B-LOCAL-VERIFICATION.md`。`passed_local` 仅表示本地测试通过，不等同于 Gate B 总体验收通过。各项状态须以当前版本的验证记录为准。

## 3. 外部环境验收（必须人工执行）

以下项目未在本地模拟结果中自动判定通过，必须由执行人在真实环境完成并附上证据。

### Cursor

- [ ] 将 FAES 仓库中的 canonical Skill 发布到测试项目 `.cursor/skills/`。
- [ ] Cursor 能发现该 Skill，并能打开 / 读取 `SKILL.md`。
- [ ] 使用一个低风险测试任务触发 Skill，确认执行步骤与预期一致。
- [ ] 保存 Cursor 版本、测试项目提交号、Skill 名称、执行记录或截图。

### Codex

- [ ] 发布到测试项目 `.agents/skills/`。
- [ ] Codex 能发现并读取该 Skill。
- [ ] 使用低风险测试任务触发 Skill，确认执行步骤与预期一致。
- [ ] 保存 Codex 版本、测试项目提交号、Skill 名称、执行记录或截图。

### Claude Code

- [ ] 发布到测试项目 `.claude/skills/`。
- [ ] Claude Code 能发现并读取该 Skill。
- [ ] 使用低风险测试任务触发 Skill，确认执行步骤与预期一致。
- [ ] 保存 Claude Code 版本、测试项目提交号、Skill 名称、执行记录或截图。

### 安全与恢复

- [ ] 目标目录存在同名但无 `faes_managed: true` 标记文件时，同步必须失败且原文件字节不变。
- [ ] dry-run 前后对目标目录执行文件清单与哈希对比，确认没有写入。
- [ ] apply 后确认备份清单和备份文件完整。
- [ ] rollback 后确认更新文件恢复、新建文件删除。
- [ ] 对缺失 manifest、缺失备份文件等异常输入确认失败关闭，不发生越界写入。

## 4. CI 验收

- [ ] 将仓库推送到 GitHub。
- [ ] 确认 Push 触发 `FAES CI` 并成功。
- [ ] 创建 Pull Request，确认 PR 检查成功。
- [ ] 故意引入一个测试失败，确认 CI 阻断；修复后确认恢复通过。
- [ ] 记录 GitHub Actions run URL 和 commit SHA。

## 5. 规范冻结前置条件

- [ ] Gate A RC3 候选规范、Schema 及跨字段语义规则完成最终一致性审查。
- [ ] 由负责人确认权威规范包及版本，正式冻结后同步最终版本至 `specs/`。
- [ ] 确认仓库 `VERSION`、规范版本、Schema 版本和适配器配置版本的兼容关系。

## 6. 当前声明

本清单是 Gate B 验收依据，不代表验收已经完成。自动化测试通过仅能证明本地代码路径在测试覆盖范围内符合预期；不能替代 GitHub Actions 实际运行，也不能替代 Cursor、Codex、Claude Code 的真实运行时验证。

最终结论应由负责人在所有必需项完成后填写：

- 验收结论：`pending_external`
- 验收人：待填写
- 验收日期：待填写
- CI Run URL：待填写
- 三工具验证证据：待填写
