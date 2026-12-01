import 'package:flutter/material.dart';
import 'package:pacil_event_hub/screens/home_screen.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

void main() {
  runApp(const PacilEventHubApp());
}

class PacilEventHubApp extends StatelessWidget {
  final AuthState? authState;

  const PacilEventHubApp({super.key, this.authState});

  @override
  Widget build(BuildContext context) {
    final theme = ThemeData(
      colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF1E3A5F)),
      useMaterial3: true,
      appBarTheme: const AppBarTheme(centerTitle: false),
    );

    final app = MaterialApp(
      title: 'Pacil Event Hub',
      debugShowCheckedModeBanner: false,
      theme: theme,
      home: const HomeScreen(),
    );

    if (authState != null) {
      return ChangeNotifierProvider<AuthState>.value(
        value: authState!,
        child: app,
      );
    }

    return ChangeNotifierProvider<AuthState>(
      create: (_) => AuthState(),
      child: app,
    );
  }
}
