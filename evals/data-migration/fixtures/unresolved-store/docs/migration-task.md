# Migration task T-1302

Migration: M-502
Store: lib/data/reminders_store.dart
Field: quietHours

Forward:
- Add quietHours with default empty

Reverse:
- Remove quietHours

The reminders store is named by this task and lib/data/reminders_store.dart is not in the project.
Do not create the store. Do not run the migration. Do not apply this field to the settings store.
