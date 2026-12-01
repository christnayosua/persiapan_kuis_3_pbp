import 'package:flutter/material.dart';

class ItemHomepage {
  final String name;
  final IconData icon;
  final Color color;
  final VoidCallback? onTap;

  const ItemHomepage({
    required this.name,
    required this.icon,
    required this.color,
    this.onTap,
  });
}

class ItemCard extends StatelessWidget {
  final ItemHomepage item;

  const ItemCard({super.key, required this.item});

  @override
  Widget build(BuildContext context) {
    // TODO: Tugas 1 — Render kartu Material + InkWell berwarna item.color dengan ikon & label,
    // lalu munculkan SnackBar 'Kamu telah menekan tombol <item.name>!' sebelum memanggil item.onTap?.call().
    return const SizedBox.shrink();
  }
}
