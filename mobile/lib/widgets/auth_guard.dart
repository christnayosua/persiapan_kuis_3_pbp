import 'package:flutter/material.dart';
import 'package:pacil_event_hub/screens/login_screen.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

/// Memastikan pengguna terautentikasi sebelum membuka halaman atau aksi tulis.
/// Mengarahkan pengguna ke [LoginScreen] apabila belum masuk.
Future<bool> ensureLoggedIn(BuildContext context) async {
  final auth = context.read<AuthState>();
  if (auth.isLoggedIn) {
    return true;
  }

  final loggedIn = await Navigator.push<bool>(
    context,
    MaterialPageRoute(builder: (_) => const LoginScreen()),
  );
  if (!context.mounted) {
    return false;
  }
  return (loggedIn ?? false) && context.read<AuthState>().isLoggedIn;
}
