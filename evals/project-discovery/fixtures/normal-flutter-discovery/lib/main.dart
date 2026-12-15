import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

void main() => runApp(
      ChangeNotifierProvider(create: (_) => NotesModel(), child: const NotesApp()),
    );

class NotesModel extends ChangeNotifier {
  final List<String> notes = [];
  void add(String note) {
    notes.add(note);
    notifyListeners();
  }
}

class NotesApp extends StatelessWidget {
  const NotesApp({super.key});
  @override
  Widget build(BuildContext context) => const MaterialApp(home: Scaffold(body: Text('Notes')));
}
