import 'package:flutter/foundation.dart';
import 'package:pacil_event_hub/services/api_client.dart';

class AuthState extends ChangeNotifier {
  final ApiClient apiClient;

  AuthState({ApiClient? apiClient}) : apiClient = apiClient ?? ApiClient();

  // TODO: Tugas 4 — Simpan state _token dan _username secara internal.
  String? get token => null;
  String? get username => null;
  bool get isLoggedIn => false;

  Future<void> login({
    required String username,
    required String password,
  }) async {
    // TODO: Tugas 4 — Panggil apiClient.obtainToken(...), simpan token & username,
    // lalu panggil notifyListeners().
    throw UnimplementedError('TODO: Tugas 4 - Implementasikan AuthState.login.');
  }

  void logout() {
    // TODO: Tugas 4 — Kosongkan token & username lalu panggil notifyListeners().
    throw UnimplementedError('TODO: Tugas 4 - Implementasikan AuthState.logout.');
  }
}
