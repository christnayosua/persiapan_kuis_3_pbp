import 'package:flutter/material.dart';

class EventListScreen extends StatefulWidget {
  const EventListScreen({super.key});

  @override
  State<EventListScreen> createState() => _EventListScreenState();
}

class _EventListScreenState extends State<EventListScreen> {
  // TODO: Tugas 5 — Inisialisasi Future<List<CampusEvent>> di initState() via context.read<ApiClient>(),
  // tambahkan pencarian Key('search_events_field'), filter kategori ChoiceChip,
  // FutureBuilder + RefreshIndicator + Retry Key('retry_button'), serta FAB Key('fab_add_event').

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Daftar Acara Kampus')),
      body: const SizedBox.shrink(),
    );
  }
}
