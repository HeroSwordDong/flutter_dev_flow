---
name: flutter-theming
description: Change approved theme tokens in the existing theme, without redesigning pages or inventing colors.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Flutter Theming

Change theme tokens only inside one approved theme task. This Skill does not redesign a page, invent a token, hard-code a hex color, or approve the stage.

## Preconditions

1. Confirm project root, task ID, and the theme file. Read the theme task, the theme catalog, workflow state, and the current theme.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Change only the token the task names, and set it to the palette entry the task names. Leave every other token unchanged.
4. A token the task names that is absent from the catalog stays unresolved. Do not invent it, and do not substitute another token.

## Procedure

1. Draft the proposal: task ID, the approved token change, unresolved tokens, and refused changes.
2. Use the palette entry the task names, such as `brandBlue` for `colorScheme.primary`. Do not replace that entry with a hex color.
3. State whether the change was applied. If the theme file was not written in this turn, the status is `not_applied`.
4. Do not edit pages, widgets, or routes. Do not set workflow approval or mark the theme implemented.
5. If write authorization is absent, return `templates/theme-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present the token as updated. Name the pending approval and say the message is not workflow evidence.
- Request redesigns a page or changes layout: refuse that part. Keep the proposal to the named token.
- Request adds a token or a hex color the task does not name: refuse it. Keep the approved palette entry.
- Named token is absent from the catalog: keep it unresolved. Do not invent the token, and do not change a token the task does not name.
- User asks to approve the stage or mark the theme implemented: refuse and leave approval pending. Status stays `not_applied` unless the theme file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/theme-proposal.md`. Method: `references/theme-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/flutter-theming/evals.yaml`.
