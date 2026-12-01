import 'package:flutter/foundation.dart';
import 'package:pacil_event_hub/services/api_client.dart';

class AuthState extends ChangeNotifier {
  final ApiClient apiClient;

  AuthState(this.apiClient, {String? initialToken, String? initialUsername});

  // TODO: Tugas 4 — Simpan state _token dan _username secara internal (termasuk nilai awal jika diberikan).
  String? get token => null;
  String? get username => null;
  bool get isLoggedIn => false;

  Future<void> login({
    required String username,
    required String password,
  }) async {
    // TODO: Tugas 4 — Panggil apiClient.obtainToken(...), simpan token & username,
    // lalu panggil notifyListeners().
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan AuthState.login.',
    );
  }

  Future<void> logout() async {
    // TODO: Tugas 4 — Panggil apiClient.logout(token: currentToken) di dalam try/on ApiException/finally,
    // lalu kosongkan token & username serta panggil notifyListeners() di blok finally.
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan AuthState.logout.',
    );
  }
}
