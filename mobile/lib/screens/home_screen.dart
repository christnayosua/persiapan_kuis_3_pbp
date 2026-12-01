import 'package:flutter/material.dart';
import 'package:pacil_event_hub/screens/event_form_screen.dart';
import 'package:pacil_event_hub/screens/event_list_screen.dart';
import 'package:pacil_event_hub/screens/login_screen.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:pacil_event_hub/widgets/auth_guard.dart';
import 'package:pacil_event_hub/widgets/info_card.dart';
import 'package:pacil_event_hub/widgets/item_card.dart';
import 'package:pacil_event_hub/widgets/left_drawer.dart';
import 'package:provider/provider.dart';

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
    final auth = context.watch<AuthState>();
    final theme = Theme.of(context);

    final items = <ItemHomepage>[
      ItemHomepage(
        name: 'Daftar Acara',
        icon: Icons.event_note,
        color: const Color(0xFF1E3A5F),
        onTap: () {
          Navigator.push(
            context,
            MaterialPageRoute(builder: (_) => const EventListScreen()),
          );
        },
      ),
      ItemHomepage(
        name: 'Tambah Acara',
        icon: Icons.add_box_outlined,
        color: const Color(0xFF2B6CB0),
        onTap: () async {
          if (!await ensureLoggedIn(context)) {
            return;
          }
          if (!context.mounted) return;
          Navigator.push(
            context,
            MaterialPageRoute(builder: (_) => const EventFormScreen()),
          );
        },
      ),
      if (auth.isLoggedIn)
        ItemHomepage(
          name: 'Keluar',
          icon: Icons.logout,
          color: const Color(0xFFC53030),
          onTap: () async {
            await context.read<AuthState>().logout();
          },
        )
      else
        ItemHomepage(
          name: 'Masuk',
          icon: Icons.login,
          color: const Color(0xFF2F855A),
          onTap: () {
            Navigator.push(
              context,
              MaterialPageRoute(builder: (_) => const LoginScreen()),
            );
          },
        ),
    ];

    return Scaffold(
      appBar: AppBar(title: const Text('Pacil Event Hub')),
      drawer: const LeftDrawer(),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Row(
                children: [
                  Expanded(
                    child: InfoCard(title: 'Nama', content: studentName),
                  ),
                  const SizedBox(width: 8),
                  Expanded(
                    child: InfoCard(title: 'NPM', content: studentNpm),
                  ),
                  const SizedBox(width: 8),
                  Expanded(
                    child: InfoCard(title: 'Kelas', content: studentClass),
                  ),
                ],
              ),
              const SizedBox(height: 16),
              Container(
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(
                  color: theme.colorScheme.primaryContainer.withValues(
                    alpha: 0.45,
                  ),
                  borderRadius: BorderRadius.circular(14),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Selamat datang di Pacil Event Hub',
                      style: theme.textTheme.titleMedium?.copyWith(
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 6),
                    Text(
                      auth.isLoggedIn
                          ? 'Masuk sebagai ${auth.username}. Anda dapat membuat acara dan melakukan RSVP.'
                          : 'Mode Tamu — masuk terlebih dahulu untuk menambahkan acara atau melakukan RSVP.',
                      style: theme.textTheme.bodyMedium,
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 20),
              Text(
                'Menu Utama',
                style: theme.textTheme.titleMedium?.copyWith(
                  fontWeight: FontWeight.w700,
                ),
              ),
              const SizedBox(height: 12),
              GridView.count(
                crossAxisCount: 3,
                crossAxisSpacing: 10,
                mainAxisSpacing: 10,
                childAspectRatio: 0.92,
                shrinkWrap: true,
                physics: const NeverScrollableScrollPhysics(),
                children: items.map((item) => ItemCard(item: item)).toList(),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
