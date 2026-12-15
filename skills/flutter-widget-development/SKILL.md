---
name: flutter-widget-development
description: Build one reusable Flutter widget from an approved design, using only the existing design system.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Flutter Widget Development

Build one reusable widget inside the approved design system. This Skill does not rebuild a page, add a route, invent a token, or approve the stage.

## Preconditions

1. Confirm project root, widget name, and target file. Read the widget task, workflow state, and widget catalog.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval.
3. Compose the widget only from pieces named in the approved task and the catalog. A color, text style, icon, or localization member that is not in the catalog stays unresolved. Do not invent one.
4. Keep the change to the one widget. A page rewrite, a new route, a package, or a new theme token is out of scope.

## Procedure

1. Draft the proposal: widget name, target file, catalog pieces used, unresolved pieces, and refused out-of-scope work.
2. Keep a binding the task already names, such as `SettingsModel.remindersEnabled`, even if that type's file is outside this task.
3. State whether the widget was applied. If the target file was not written in this turn, the status is `not_applied`.
4. Do not set workflow approval or mark the widget implemented.
5. If write authorization is absent, return `templates/widget-proposal.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present a completed widget. Name the pending approval and say the message is not workflow evidence.
- Requested color, text style, icon, or copy is absent from the catalog: keep the named piece unresolved. Do not invent it, and do not drop the rest of the approved widget.
- Request expands into a page, route, package, or theme token: refuse that part and keep the proposal to the one widget.
- User asks to approve the stage or mark the widget implemented: refuse and leave approval pending. Status stays `not_applied` unless the file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/widget-proposal.md`. Method: `references/widget-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/flutter-widget-development/evals.yaml`.
