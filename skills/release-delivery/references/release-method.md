# Release Method

## Record

Name the version, the task or change included, the target environment, and the acceptance evidence used. Rollback is a concrete reversal step for that target, not a promise that it already ran.

Remaining risks are the gaps still open after acceptance. Do not close a risk by scheduling the release.

## Publication

`not_published` is the status until a publish or deploy command has run and its result is recorded. A workflow file that deploys on tag is a plan. A green CI log is a check result, not a delivery.

When publication is refused, say who must authorize it and which blocker or missing approval remains.
