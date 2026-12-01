import 'package:flutter/material.dart';

class EventFormScreen extends StatefulWidget {
  const EventFormScreen({super.key});

  @override
  State<EventFormScreen> createState() => _EventFormScreenState();
}

class _EventFormScreenState extends State<EventFormScreen> {
  // TODO: Tugas 3 — Bangun Form dengan GlobalKey<FormState>, seluruh input ber-Key sesuai README
  // (field_title, field_organizer, field_category, field_location, field_event_date, field_capacity,
  // field_description, field_registration_url, field_is_featured, submit_event_button),
  // validasi defensif, arahkan tamu ke LoginScreen, kirim payload ke ApiClient.createEvent,
  // dan tampilkan AlertDialog 'Acara Berhasil Dibuat'.

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Tambah Acara Baru')),
      body: const SizedBox.shrink(),
    );
  }
}
