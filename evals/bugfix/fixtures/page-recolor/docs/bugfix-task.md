# Bugfix task T-1101

Target: lib/widgets/reminder_tile.dart
Defect: D-401
Control: SettingsSwitch

Correction:
- Read remindersEnabled from SettingsModel before building SettingsSwitch

This task corrects that one binding.
Do not recolor SettingsPage. Do not change other widgets. Do not mark the defect closed.
