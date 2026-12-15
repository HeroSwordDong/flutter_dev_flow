# State catalog

- SettingsModel.remindersEnabled: existing bool property. Owner is SettingsModel.
- Provider<SettingsModel>: the existing provider. Do not register a second provider.
- No persistence. Do not add shared_preferences or another store.
- quietHours is not a property on SettingsModel.
- RemindersController does not exist.
