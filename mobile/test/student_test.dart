import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/screens/event_form_screen.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

void main() {
  group('Pengujian Mandiri Mahasiswa', () {
    test(
      'CampusEvent.fromJson menangani field opsional bernilai null dengan aman',
      () {
        final json = <String, dynamic>{
          'id': '22222222-2222-4222-8222-222222222222',
          'title': 'Klinik Kode Basdat',
          'organizer': 'Asdos Basdat',
          'category': 'asistensi',
          'location': 'Lab 1103',
          'event_date': '2026-12-18',
          'capacity': 45,
          'description': 'Pendalaman query SQL kompleks dan normalisasi.',
          'registration_url': null,
        };

        final event = CampusEvent.fromJson(json);

        expect(event.id, '22222222-2222-4222-8222-222222222222');
        expect(event.registrationUrl, isNull);
        expect(event.isFeatured, isFalse);
        expect(event.rsvpCount, 0);
        expect(event.categoryLabel, 'Asistensi');
      },
    );

    testWidgets(
      'EventFormScreen menampilkan pesan validasi saat form kosong dikirim',
      (tester) async {
        final apiClient = ApiClient(baseUrl: 'http://test.local');
        await tester.pumpWidget(
          MultiProvider(
            providers: [
              Provider<ApiClient>.value(value: apiClient),
              ChangeNotifierProvider<AuthState>(
                create: (_) => AuthState(apiClient),
              ),
            ],
            child: const MaterialApp(home: EventFormScreen()),
          ),
        );

        final submitButton = find.byKey(const Key('submit_event_button'));
        await tester.ensureVisible(submitButton);
        await tester.tap(submitButton);
        await tester.pump();

        expect(find.text('Judul acara wajib diisi.'), findsOneWidget);
        expect(find.text('Penyelenggara wajib diisi.'), findsOneWidget);
        expect(find.text('Deskripsi acara wajib diisi.'), findsOneWidget);
      },
    );
  });
}
