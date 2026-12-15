# Scripts

- `validate_workflow.py`: JSON Schema、阶段语义、Gate/审批及状态快照转换校验。
- `validate_adapters.py`: Cursor、Codex、Claude Code 目标目录与安全策略契约校验。
- `sync_skills.py`: 发布 canonical Skill 目录中的完整文件包（包括嵌套 references/templates），提供 dry-run/apply、diff、JSON 报告、逐文件备份与回滚。

同步器默认 dry-run。写入必须显式提供 `--apply`。回滚必须明确指定备份目录。
