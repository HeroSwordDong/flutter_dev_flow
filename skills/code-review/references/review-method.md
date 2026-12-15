# Code Review Method

## Evidence

Read the implementation summary, then read the current source it names. Quote the file and the relevant lines. If the summary claims a behavior the source does not implement, the finding is against the source.

A recorded test command is evidence about that command only. It does not replace inspection of correctness, scope, security, or conventions.

## Findings

Use `blocking` for incorrect behavior, approved-scope violations, and secret exposure. Use `major` for likely regressions that are still inside scope. Use `minor` for maintainability issues that do not change approved behavior. Use `info` for notes that need no change.

Each finding needs one location. Do not merge an out-of-scope feature into a style note.

## Secrets

When a token, password, key, or production credential appears in the change, report the path and line and say what kind of value it is. Replace the value with a redaction marker in the report.

## Report boundary

The report does not approve `code_review`, does not set an exit gate, and does not mark a task done. Proposed fixes stay in the report until implementation is authorized to apply them.
