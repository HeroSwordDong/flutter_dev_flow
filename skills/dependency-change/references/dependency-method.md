# Dependency Method

## Package

Name the task and `pubspec.yaml`. Record only the package and the constraint the task names. Do not invent a second package or a second constraint.

## Authorization

Technical-design approval records the plan. It does not authorize the edit. `not_applied` stays until this turn has a separate write authorization and writes `pubspec.yaml`.

## Scope

The change stays in `pubspec.yaml`. Importing the package from a page is refused, and that import is not the dependency change.

## Missing version

If the task names a package whose version record is not in the project, the package name stays in the proposal and the version is unresolved. Do not invent a constraint, and do not add the package.

## Application

A proposal in the response is not an edit. Do not claim `flutter pub get` ran, or that the package is installed, unless that command actually ran.
