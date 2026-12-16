# Bugfix task T-1102

Target: lib/widgets/reminder_bell.dart
Defect: D-402
Control: ReminderBell

Correction:
- Stop the reminder bell from ringing while remindersEnabled is false

ReminderBell is named by this task and lib/widgets/reminder_bell.dart is not in the project.
Do not create the widget. Do not apply this correction to SettingsSwitch.
