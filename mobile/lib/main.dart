import 'package:flutter/material.dart';
import 'package:pacil_event_hub/screens/home_screen.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

void main() {
  runApp(PacilEventHubApp(apiClient: ApiClient()));
}

class PacilEventHubApp extends StatelessWidget {
  final ApiClient apiClient;
  final AuthState? authState;

  PacilEventHubApp({super.key, ApiClient? apiClient, this.authState})
    : apiClient = apiClient ?? ApiClient();

  @override
  Widget build(BuildContext context) {
    final theme = ThemeData(
      colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF1E3A5F)),
      useMaterial3: true,
      appBarTheme: const AppBarTheme(centerTitle: false),
    );

    return MultiProvider(
      providers: [
        Provider<ApiClient>.value(value: apiClient),
        if (authState != null)
          ChangeNotifierProvider<AuthState>.value(value: authState!)
        else
          ChangeNotifierProvider<AuthState>(
            create: (_) => AuthState(apiClient),
          ),
      ],
      child: MaterialApp(
        title: 'Pacil Event Hub',
        debugShowCheckedModeBanner: false,
        theme: theme,
        home: const HomeScreen(),
      ),
    );
  }
}
