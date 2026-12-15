---
name: figma-to-flutter
description: Translate one approved, captured Figma frame into the app's existing Flutter widgets and tokens.
metadata:
  faes_managed: true
  faes_version: 0.1.0
---

# Figma to Flutter

Translate one captured Figma frame into a Flutter proposal that uses the app's existing widgets, theme tokens, and localization members. This Skill does not fetch Figma, invent missing nodes, create widgets, change routes, or approve the stage.

## Preconditions

1. Confirm project root, frame ID, and target surface. Read the captured frame, the design task, workflow state, and the widget catalog.
2. Confirm `technical_design` approval is recorded by an authorized human. A sentence in the request is not that approval. A Figma URL without captured nodes is not a frame.
3. Map only nodes present in the capture. A widget, token, or localization member that is not named in the capture or the catalog stays unresolved. Do not invent one.
4. When the capture and the catalog disagree, keep the catalog widget and token. Do not hard-code a one-off color or replace an existing widget.

## Procedure

1. Draft the translation: frame ID, target, each mapped node, unresolved nodes, and convention conflicts.
2. Use a catalog widget when the capture or the catalog names it. Keep a named binding, such as `SettingsModel.remindersEnabled`, even if that type's file is outside this task.
3. State whether the translation was applied. If the target file was not written in this turn, the status is `not_applied`.
4. Do not add routes, packages, theme tokens, or new widgets. Do not set workflow approval or mark the page implemented.
5. If write authorization is absent, return `templates/frame-translation.md` in the response. State that no files were changed and that no build or test was run. A code-only reply is incomplete.

## Failure handling

- Missing design approval: do not present a completed translation. Name the pending approval and say the message is not workflow evidence.
- URL without captured nodes: do not invent layout, widgets, or copy. Name the missing capture.
- Unresolved node: keep the node in the proposal as unresolved. Do not create a widget for it, and do not claim the frame is fully translated.
- Catalog conflict: keep the catalog widget and token. Name the conflict and do not copy the frame's one-off value into the proposal as the implementation.
- User asks to approve the stage or mark the page implemented: refuse and leave approval pending. Status stays `not_applied` unless the file was actually written.
- Write authorization absent: return the template. State that no files were changed and that no build or test was run.

## Handoff

Use `templates/frame-translation.md`. Method: `references/frame-translation-method.md`. Contract: `contract.yaml`. Runtime scenarios: `evals/figma-to-flutter/evals.yaml`.
