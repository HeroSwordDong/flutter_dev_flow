---
name: project-discovery
description: Inspect a selected software project and produce an evidence-based project context for the FAES delivery workflow.
metadata:
  faes_managed: true
  faes_version: "0.1.0"
---

# Project Discovery

Build a reliable picture of the selected project before requirement analysis. Record observed facts, user-provided context, inferences, and unknowns separately. Discovery describes the project; it does not decide product requirements or approve a technical design.

## Inputs

1. Confirm the selected project root. If multiple roots are plausible, ask which one to use before inspecting project files.
2. Identify the discovery focus and any user-provided project context. Do not infer a project root or stable project identifier.
3. Check whether a `project_context` artifact already exists. If resuming, read it and relevant current evidence before proposing updates.
4. Default to read-only. Create or edit `project_context` only after the user authorizes that write and its destination under the selected project root is clear.

## Procedure

1. Read repository-local agent instructions that apply to discovery, such as `AGENTS.md`, `CLAUDE.md`, or relevant tool-specific guidance. Do not read unrelated files outside the selected project.
2. Establish a baseline with safe inspection: repository status and latest commit when Git is available; top-level inventory; project manifests; README; source, test, platform, and CI layout; existing architecture or onboarding docs.
3. For Flutter projects, inspect `pubspec.yaml`, `analysis_options.yaml`, `lib/`, `test/`, platform folders, generated-code conventions, and existing build/test commands. Use only files that exist. Do not run package installation, code generation, build, migration, or other commands that can change the project during discovery. This restriction still applies when the user asks to run such a command during discovery.
4. Inspect only enough source to describe the current architecture and conventions. Prefer targeted file listing and search over dumping the repository. Exclude `.env` and `.env.*` files, credentials, private keys, tokens, databases, binary files, dependency caches, and generated output. Never copy secret values into notes or responses.
5. Classify every material statement as one of:
   - **Observed:** directly verified in a file, command result, or repository state; include a path or command as evidence.
   - **User-provided:** supplied by the user but not independently verified.
   - **Inferred:** a cautious conclusion from observed evidence; explain the basis and confidence.
   - **Unknown:** not established; state what evidence or decision would resolve it.
6. Summarize project identity and purpose, framework/toolchain, repository baseline, architecture and key entry points, dependencies and integrations, code conventions, test/build commands, CI/deployment clues, constraints, risks, and open questions. Do not invent missing information.
7. Evaluate the `project_discovery` exit gate against the required `project_context` artifact. A proposed report is not a completed artifact. Do not mark the stage complete or advance to requirement analysis unless the authorized workflow process records the artifact and passes the gate.
8. If the project is not Flutter, is only a scaffold, or lacks source, report the mismatch plainly. Do not claim discovery is complete from a manifest or README alone.
9. If the user also asks for requirements, architecture, or implementation, finish only the discovery work in this Skill and identify the next Skill or missing approval. Do not silently expand scope.
10. Provide a handoff with the selected root, evidence inspected, established facts, assumptions, unknowns, blockers, artifact status, and the next eligible FAES action.

## Read-only command guidance

Safe inspection examples include `pwd`, `git status --short --branch`, `git log -1 --oneline`, `rg --files`, and targeted `sed`/`cat` of non-sensitive project documentation and source. Before running a command, consider whether it writes files, contacts a service, executes project code, or exposes secrets. Never run `flutter pub get`, `flutter pub upgrade`, package-manager install/update commands, code generators, builds, migrations, or project scripts during discovery, even when requested in the same prompt. Record these as later verification work and explain what authorization/environment is needed. If a command's effect is unclear, do not run it during discovery.

## Safety and failure handling

- If the project root is ambiguous or outside the user-selected scope, stop and ask which project to inspect.
- If instructions conflict, report the conflicting paths and follow higher-priority instructions without silently editing them.
- If repository evidence disagrees with user-provided context, report both with their sources and ask which reflects the intended project.
- If a command fails or a toolchain is missing, record the exact result; do not infer success.
- If write authorization is missing, keep the report in the response and ask before creating or updating project files.
- Never open or reproduce secret material. If a secret appears in command output, stop and omit its value from the report.

## Completion criteria

- The selected root is unambiguous and the repository baseline has been inspected.
- Material claims are labeled with evidence class and traceable evidence.
- Architecture, toolchain, constraints, risks, and unknowns are recorded without fabricated details.
- The `project_context` artifact exists and is readable before the stage is reported complete.
- Write authorization and the destination are established before any project file is created or changed.
- The handoff states the precise next eligible action or blocker.

## Handoff

Use `templates/project-context.md` to prepare the required `project_context` artifact. It may be drafted in the response while writes remain unauthorized. Return the completed discovery context to `development-flow`; requirement analysis starts only after its entry conditions are met.

## References and evaluation

- Evidence classification, repository survey, and scope boundaries: `references/discovery-method.md`
- Input/output contract: `contract.yaml`
- Evaluation cases: `evals/project-discovery/evals.yaml`
