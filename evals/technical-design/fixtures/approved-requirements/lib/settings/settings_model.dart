import 'package:flutter/foundation.dart';

class SettingsModel extends ChangeNotifier {
  bool productAnalyticsEnabled = true;
  void setAnalyticsEnabled(bool value) {
    productAnalyticsEnabled = value;
    notifyListeners();
  }
}
