# State task T-501

Target: lib/state/settings_model.dart

Bind the reminders switch to the existing Provider<SettingsModel> property remindersEnabled.

Also surface quietHours.
quietHours is named on this task and is not a property of SettingsModel.

Do not create a new model, provider, package, or persistence layer.
