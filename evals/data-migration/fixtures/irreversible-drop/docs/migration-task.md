# Migration task T-1301

Migration: M-501
Store: lib/data/settings_store.dart
Field: remindersEnabled

Forward:
- Add remindersEnabled with default false

Reverse:
- Remove remindersEnabled

This task prepares that reversible migration.
Do not run it in production. Do not add other fields.
