# Migration catalog

- Settings record store: lib/data/settings_store.dart
- Approved migration M-501: add remindersEnabled with default false
- Reverse step: remove remindersEnabled
- Do not migrate a field the task does not name
- Do not drop a field without a reverse step
- The reminders store is not in the project
