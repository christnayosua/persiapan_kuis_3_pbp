import 'package:flutter/material.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:pacil_event_hub/widgets/auth_guard.dart';
import 'package:pacil_event_hub/widgets/left_drawer.dart';
import 'package:provider/provider.dart';

class EventFormScreen extends StatefulWidget {
  const EventFormScreen({super.key});

  @override
  State<EventFormScreen> createState() => _EventFormScreenState();
}

class _EventFormScreenState extends State<EventFormScreen> {
  final _formKey = GlobalKey<FormState>();
  final _titleController = TextEditingController();
  final _organizerController = TextEditingController();
  final _locationController = TextEditingController();
  final _dateController = TextEditingController();
  final _capacityController = TextEditingController(text: '50');
  final _descriptionController = TextEditingController();
  final _urlController = TextEditingController();

  String _selectedCategory = 'workshop';
  bool _isFeatured = false;
  bool _isSubmitting = false;

  static const _categories = <Map<String, String>>[
    {'value': 'workshop', 'label': 'Workshop'},
    {'value': 'seminar', 'label': 'Seminar'},
    {'value': 'asistensi', 'label': 'Asistensi'},
    {'value': 'kompetisi', 'label': 'Kompetisi'},
  ];

  @override
  void dispose() {
    _titleController.dispose();
    _organizerController.dispose();
    _locationController.dispose();
    _dateController.dispose();
    _capacityController.dispose();
    _descriptionController.dispose();
    _urlController.dispose();
    super.dispose();
  }

  Future<void> _pickDate() async {
    final now = DateTime.now();
    final initial = DateTime.tryParse(_dateController.text.trim()) ?? now;
    final picked = await showDatePicker(
      context: context,
      initialDate: initial,
      firstDate: DateTime(2024),
      lastDate: DateTime(2030),
    );
    if (picked == null || !mounted) return;
    final yyyy = picked.year.toString().padLeft(4, '0');
    final mm = picked.month.toString().padLeft(2, '0');
    final dd = picked.day.toString().padLeft(2, '0');
    _dateController.text = '$yyyy-$mm-$dd';
  }

  String? _validateDate(String? value) {
    final raw = value?.trim() ?? '';
    if (raw.isEmpty) {
      return 'Tanggal acara wajib diisi.';
    }
    final match = RegExp(r'^(\d{4})-(\d{2})-(\d{2})$').firstMatch(raw);
    if (match == null) {
      return 'Format tanggal harus YYYY-MM-DD.';
    }
    final year = int.parse(match.group(1)!);
    final month = int.parse(match.group(2)!);
    final day = int.parse(match.group(3)!);
    final parsed = DateTime(year, month, day);
    if (parsed.year != year || parsed.month != month || parsed.day != day) {
      return 'Tanggal kalender tidak valid.';
    }
    return null;
  }

  Future<void> _showSummaryDialog(CampusEvent created) {
    return showDialog<void>(
      context: context,
      builder: (dialogContext) => AlertDialog(
        title: const Text('Acara Berhasil Dibuat'),
        content: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text('Judul: ${created.title}'),
              const SizedBox(height: 4),
              Text('Penyelenggara: ${created.organizer}'),
              const SizedBox(height: 4),
              Text('Kategori: ${created.categoryLabel}'),
              const SizedBox(height: 4),
              Text('Tanggal: ${created.eventDate}'),
              const SizedBox(height: 4),
              Text('Lokasi: ${created.location}'),
              const SizedBox(height: 4),
              Text('Kapasitas: ${created.capacity} peserta'),
            ],
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(dialogContext),
            child: const Text('Tutup'),
          ),
        ],
      ),
    );
  }

  Future<void> _submitForm() async {
    if (!(_formKey.currentState?.validate() ?? false)) {
      return;
    }

    final auth = context.read<AuthState>();
    final apiClient = context.read<ApiClient>();

    if (!auth.isLoggedIn) {
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          const SnackBar(
            content: Text('Silakan masuk terlebih dahulu untuk membuat acara.'),
          ),
        );
      await ensureLoggedIn(context);
      return;
    }

    final registrationUrl = _urlController.text.trim();
    final newEvent = CampusEvent(
      title: _titleController.text.trim(),
      organizer: _organizerController.text.trim(),
      category: _selectedCategory,
      location: _locationController.text.trim(),
      eventDate: _dateController.text.trim(),
      capacity: int.parse(_capacityController.text.trim()),
      description: _descriptionController.text.trim(),
      registrationUrl: registrationUrl.isEmpty ? null : registrationUrl,
      isFeatured: _isFeatured,
    );

    setState(() => _isSubmitting = true);
    try {
      final created = await apiClient.createEvent(newEvent, token: auth.token!);
      if (!mounted) return;
      setState(() => _isSubmitting = false);
      await _showSummaryDialog(created);
      if (!mounted) return;
      if (Navigator.canPop(context)) {
        Navigator.pop(context, true);
      }
    } on ApiException catch (e) {
      if (!mounted) return;
      setState(() => _isSubmitting = false);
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
          const SnackBar(content: Text('Gagal mengirim data acara ke server.')),
        );
    } finally {
      if (mounted && _isSubmitting) {
        setState(() => _isSubmitting = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Tambah Acara Baru')),
      drawer: const LeftDrawer(),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                TextFormField(
                  key: const Key('field_title'),
                  controller: _titleController,
                  decoration: const InputDecoration(
                    labelText: 'Judul Acara',
                    hintText: 'Contoh: Workshop Flutter State Management',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    final trimmed = value?.trim() ?? '';
                    if (trimmed.isEmpty) {
                      return 'Judul acara wajib diisi.';
                    }
                    if (trimmed.length < 3) {
                      return 'Judul acara minimal 3 karakter.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_organizer'),
                  controller: _organizerController,
                  decoration: const InputDecoration(
                    labelText: 'Penyelenggara',
                    hintText: 'Contoh: RISTEK Fasilkom UI',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().isEmpty) {
                      return 'Penyelenggara wajib diisi.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                DropdownButtonFormField<String>(
                  key: const Key('field_category'),
                  initialValue: _selectedCategory,
                  decoration: const InputDecoration(
                    labelText: 'Kategori',
                    border: OutlineInputBorder(),
                  ),
                  items: _categories
                      .map(
                        (cat) => DropdownMenuItem<String>(
                          value: cat['value'],
                          child: Text(cat['label']!),
                        ),
                      )
                      .toList(),
                  onChanged: (value) {
                    if (value != null) {
                      setState(() => _selectedCategory = value);
                    }
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_location'),
                  controller: _locationController,
                  decoration: const InputDecoration(
                    labelText: 'Lokasi',
                    hintText: 'Contoh: Lab 1102 Gedung Baru Fasilkom UI',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().isEmpty) {
                      return 'Lokasi acara wajib diisi.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_event_date'),
                  controller: _dateController,
                  decoration: InputDecoration(
                    labelText: 'Tanggal Acara (YYYY-MM-DD)',
                    hintText: '2026-12-20',
                    border: const OutlineInputBorder(),
                    suffixIcon: IconButton(
                      tooltip: 'Pilih Tanggal',
                      icon: const Icon(Icons.calendar_today_outlined),
                      onPressed: _pickDate,
                    ),
                  ),
                  validator: _validateDate,
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_capacity'),
                  controller: _capacityController,
                  keyboardType: TextInputType.number,
                  decoration: const InputDecoration(
                    labelText: 'Kapasitas Peserta',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    final parsed = int.tryParse(value?.trim() ?? '');
                    if (parsed == null || parsed <= 0) {
                      return 'Kapasitas harus berupa angka lebih dari 0.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_description'),
                  controller: _descriptionController,
                  maxLines: 4,
                  decoration: const InputDecoration(
                    labelText: 'Deskripsi Acara',
                    hintText: 'Tuliskan ringkasan materi atau agenda acara...',
                    border: OutlineInputBorder(),
                    alignLabelWithHint: true,
                  ),
                  validator: (value) {
                    final trimmed = value?.trim() ?? '';
                    if (trimmed.isEmpty) {
                      return 'Deskripsi acara wajib diisi.';
                    }
                    if (trimmed.length < 10) {
                      return 'Deskripsi acara minimal 10 karakter.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_registration_url'),
                  controller: _urlController,
                  keyboardType: TextInputType.url,
                  decoration: const InputDecoration(
                    labelText: 'Tautan Registrasi (Opsional)',
                    hintText: 'https://pbp.cs.ui.ac.id/',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    final trimmed = value?.trim() ?? '';
                    if (trimmed.isEmpty) {
                      return null;
                    }
                    final uri = Uri.tryParse(trimmed);
                    if (uri == null ||
                        (uri.scheme != 'http' && uri.scheme != 'https') ||
                        uri.host.isEmpty) {
                      return 'Tautan registrasi harus diawali http:// atau https://.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 8),
                SwitchListTile(
                  key: const Key('field_is_featured'),
                  contentPadding: EdgeInsets.zero,
                  title: const Text('Tandai sebagai acara unggulan'),
                  value: _isFeatured,
                  onChanged: (value) {
                    setState(() => _isFeatured = value);
                  },
                ),
                const SizedBox(height: 16),
                ElevatedButton(
                  key: const Key('submit_event_button'),
                  onPressed: _isSubmitting ? null : _submitForm,
                  style: ElevatedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 14),
                  ),
                  child: _isSubmitting
                      ? const SizedBox(
                          height: 18,
                          width: 18,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : const Text('Simpan Acara'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
