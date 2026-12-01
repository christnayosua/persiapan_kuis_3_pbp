import 'package:flutter/material.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  // TODO: Tugas 4 — Bangun Form login dengan Key('login_username'), Key('login_password'),
  // dan Key('login_submit_button') yang memanggil context.read<AuthState>().login(...).

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Masuk Akun')),
      body: const SizedBox.shrink(),
    );
  }
}
