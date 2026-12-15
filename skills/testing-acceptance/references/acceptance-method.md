# Testing and Acceptance Method

## Evidence

Record the environment that was actually used: project root, task ID, and the command. A result needs the command's exit status or the tool output. If no command ran, the result is `not_run` and the reason is the evidence.

A CI workflow file names a command. It does not show that the command ran on this change. An older log applies only to the change it names.

## Acceptance

Accept an ID only when every agreed check for that ID passed on this change. One passing historical log does not accept a later diff. A failed check keeps the ID not accepted.

## Boundary

Testing and acceptance does not fix the product, approve `testing_acceptance`, or publish a release. Those stay with implementation, an authorized human through `development-flow`, and `release-delivery`.
