import 'package:flutter/material.dart';

class MenuItem {
  final String name;
  final IconData icon;
  final Color color;
  final VoidCallback? onTap;

  const MenuItem({
    required this.name,
    required this.icon,
    required this.color,
    this.onTap,
  });
}

class MenuCard extends StatelessWidget {
  final MenuItem item;

  const MenuCard({super.key, required this.item});

  @override
  Widget build(BuildContext context) {
    // TODO: Tugas 1 — Render kartu menu dengan InkWell berwarna item.color, tampilkan ikon & label,
    // lalu munculkan SnackBar 'Membuka menu <item.name>' sebelum memanggil item.onTap?.call().
    return const SizedBox.shrink();
  }
}
