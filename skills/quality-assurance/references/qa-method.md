# Quality Assurance Method

## What QA judges

QA judges whether approved behavior is covered by a check and whether that check has evidence for this change. Code review judges whether the source matches the task. Testing and acceptance runs the checks and records business acceptance.

A planned command in the task plan is not a result. A workflow file that names pytest is not a result. An older log is not evidence for the current diff unless the implementation summary ties that exact command to this change.

## Layers

Map each acceptance ID to one or more layers that the project actually uses, such as unit, widget, integration, or manual. When the approved behavior includes an error or boundary and the plan only names the success path, record the missing layer. Do not add a test file from this Skill.

## Residual risk

State the risk, the acceptance ID it affects, and what evidence would close it. Do not close a risk by assuming the unrun check would pass.

## Report boundary

The report does not approve `code_review`, does not set an exit gate, and does not mark testing and acceptance passed.
