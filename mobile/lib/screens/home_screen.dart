import 'package:flutter/material.dart';

class HomeScreen extends StatelessWidget {
  final String studentName;
  final String studentNpm;
  final String studentClass;

  const HomeScreen({
    super.key,
    this.studentName = 'Burhanuddin Fasilkom',
    this.studentNpm = '2506000001',
    this.studentClass = 'PBP B',
  });

  @override
  Widget build(BuildContext context) {
    // TODO: Tugas 1 & 2 — Lengkapi Scaffold dengan AppBar('Pacil Event Hub'), LeftDrawer,
    // 3 InfoCard (Nama, NPM, Kelas), serta GridView.count berisi 3 MenuCard:
    // 'Daftar Acara', 'Tambah Acara', dan 'Masuk' / 'Keluar' sesuai AuthState.
    return const Scaffold(body: SizedBox.shrink());
  }
}
