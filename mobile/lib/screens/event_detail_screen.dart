import 'package:flutter/material.dart';
import 'package:pacil_event_hub/models/campus_event.dart';

class EventDetailScreen extends StatefulWidget {
  final CampusEvent event;

  const EventDetailScreen({super.key, required this.event});

  @override
  State<EventDetailScreen> createState() => _EventDetailScreenState();
}

class _EventDetailScreenState extends State<EventDetailScreen> {
  // TODO: Tugas 2 & 5 — Tampilkan seluruh metadata CampusEvent (termasuk chip 'Unggulan'
  // dan 'Tautan Registrasi' secara kondisional), serta tombol Key('rsvp_button') untuk toggle RSVP
  // (panggil ensureLoggedIn untuk tamu atau saat menerima HTTP 401).

  @override
  Widget build(BuildContext context) {
    return const Scaffold(body: SizedBox.shrink());
  }
}
