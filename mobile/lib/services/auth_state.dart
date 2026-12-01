import 'package:flutter/foundation.dart';
import 'package:pacil_event_hub/services/api_client.dart';

class AuthState extends ChangeNotifier {
  final ApiClient _apiClient;
  String? _token;
  String? _username;

  AuthState(this._apiClient, {String? initialToken, String? initialUsername})
    : _token = initialToken,
      _username = initialUsername;

  String? get token => _token;
  String? get username => _username;
  bool get isLoggedIn => _token != null && _token!.isNotEmpty;

  Future<void> login({
    required String username,
    required String password,
  }) async {
    final result = await _apiClient.obtainToken(
      username: username,
      password: password,
    );
    _token = result.token;
    _username = result.username;
    notifyListeners();
  }

  Future<void> logout() async {
    final currentToken = _token;
    if (currentToken == null || currentToken.isEmpty) {
      _token = null;
      _username = null;
      notifyListeners();
      return;
    }

    try {
      await _apiClient.logout(token: currentToken);
    } on ApiException {
      // Tetap hapus sesi lokal meskipun token sudah kedaluwarsa di server.
    } finally {
      _token = null;
      _username = null;
      notifyListeners();
    }
  }
}
