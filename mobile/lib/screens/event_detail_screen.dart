import 'package:flutter/material.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:pacil_event_hub/widgets/auth_guard.dart';
import 'package:provider/provider.dart';

class EventDetailScreen extends StatefulWidget {
  final CampusEvent event;

  const EventDetailScreen({super.key, required this.event});

  @override
  State<EventDetailScreen> createState() => _EventDetailScreenState();
}

class _EventDetailScreenState extends State<EventDetailScreen> {
  late bool _isRsvped;
  late int _rsvpCount;
  bool _isUpdatingRsvp = false;

  @override
  void initState() {
    super.initState();
    _isRsvped = widget.event.isRsvped;
    _rsvpCount = widget.event.rsvpCount;
  }

  Future<void> _handleToggleRsvp() async {
    final auth = context.read<AuthState>();
    final apiClient = context.read<ApiClient>();

    if (!auth.isLoggedIn) {
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          const SnackBar(
            content: Text('Silakan masuk terlebih dahulu untuk RSVP.'),
          ),
        );
      await ensureLoggedIn(context);
      return;
    }

    final eventId = widget.event.id;
    if (eventId == null || eventId.isEmpty) {
      return;
    }

    setState(() => _isUpdatingRsvp = true);
    try {
      final result = await apiClient.toggleRsvp(eventId, token: auth.token!);
      if (!mounted) return;
      setState(() {
        _isRsvped = result.isRsvped;
        _rsvpCount = result.rsvpCount;
      });
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          SnackBar(
            content: Text(
              result.isRsvped
                  ? 'Berhasil mendaftar RSVP acara.'
                  : 'RSVP acara berhasil dibatalkan.',
            ),
          ),
        );
    } on ApiException catch (e) {
      if (!mounted) return;
      if (e.statusCode == 401) {
        await auth.logout();
        if (!mounted) return;
        ScaffoldMessenger.of(context)
          ..hideCurrentSnackBar()
          ..showSnackBar(
            const SnackBar(
              content: Text('Sesi telah berakhir. Silakan masuk kembali.'),
            ),
          );
        await ensureLoggedIn(context);
        return;
      }
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(SnackBar(content: Text(e.message)));
    } catch (_) {
      if (!mounted) return;
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          const SnackBar(
            content: Text('Gagal memproses RSVP. Coba lagi nanti.'),
          ),
        );
    } finally {
      if (mounted) {
        setState(() => _isUpdatingRsvp = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final event = widget.event;
    final theme = Theme.of(context);
    final registrationUrl = event.registrationUrl?.trim();

    return Scaffold(
      appBar: AppBar(title: const Text('Detail Acara')),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  Chip(
                    label: Text(event.categoryLabel),
                    backgroundColor: theme.colorScheme.primaryContainer,
                  ),
                  if (event.isFeatured)
                    Chip(
                      avatar: const Icon(Icons.star, size: 16),
                      label: const Text('Unggulan'),
                      backgroundColor: theme.colorScheme.tertiaryContainer,
                    ),
                ],
              ),
              const SizedBox(height: 12),
              Text(
                event.title,
                style: theme.textTheme.headlineSmall?.copyWith(
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 16),
              _MetaRow(
                icon: Icons.groups_outlined,
                label: 'Penyelenggara',
                value: event.organizer,
              ),
              _MetaRow(
                icon: Icons.calendar_today_outlined,
                label: 'Tanggal',
                value: event.eventDate,
              ),
              _MetaRow(
                icon: Icons.location_on_outlined,
                label: 'Lokasi',
                value: event.location,
              ),
              _MetaRow(
                icon: Icons.people_outline,
                label: 'Peserta RSVP',
                value: '$_rsvpCount / ${event.capacity} peserta',
              ),
              if (event.ownerUsername.isNotEmpty)
                _MetaRow(
                  icon: Icons.person_outline,
                  label: 'Dipublikasikan oleh',
                  value: event.ownerUsername,
                ),
              if (registrationUrl != null && registrationUrl.isNotEmpty)
                _MetaRow(
                  icon: Icons.link,
                  label: 'Tautan Registrasi',
                  value: registrationUrl,
                ),
              const Divider(height: 28),
              Text(
                'Deskripsi Acara',
                style: theme.textTheme.titleMedium?.copyWith(
                  fontWeight: FontWeight.w700,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                event.description,
                style: theme.textTheme.bodyMedium?.copyWith(height: 1.5),
              ),
              const SizedBox(height: 24),
              ElevatedButton.icon(
                key: const Key('rsvp_button'),
                onPressed: _isUpdatingRsvp ? null : _handleToggleRsvp,
                icon: _isUpdatingRsvp
                    ? const SizedBox(
                        width: 18,
                        height: 18,
                        child: CircularProgressIndicator(strokeWidth: 2),
                      )
                    : Icon(
                        _isRsvped
                            ? Icons.event_available
                            : Icons.how_to_reg_outlined,
                      ),
                label: Text(_isRsvped ? 'Batalkan RSVP' : 'Daftar RSVP'),
                style: ElevatedButton.styleFrom(
                  padding: const EdgeInsets.symmetric(vertical: 14),
                  backgroundColor: _isRsvped
                      ? theme.colorScheme.secondaryContainer
                      : theme.colorScheme.primary,
                  foregroundColor: _isRsvped
                      ? theme.colorScheme.onSecondaryContainer
                      : theme.colorScheme.onPrimary,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _MetaRow extends StatelessWidget {
  final IconData icon;
  final String label;
  final String value;

  const _MetaRow({
    required this.icon,
    required this.label,
    required this.value,
  });

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(icon, size: 20, color: theme.colorScheme.primary),
          const SizedBox(width: 10),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  label,
                  style: theme.textTheme.labelSmall?.copyWith(
                    color: theme.colorScheme.onSurfaceVariant,
                  ),
                ),
                Text(
                  value,
                  style: theme.textTheme.bodyMedium?.copyWith(
                    fontWeight: FontWeight.w500,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
