import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:pacil_event_hub/screens/event_form_screen.dart';
import 'package:pacil_event_hub/screens/login_screen.dart';

import 'test_helpers.dart';

void main() {
  group('Tugas 3: Event Form, Validasi Input, dan Penanganan Submit', () {
    testWidgets(
      'Form menolak field kosong, judul pendek, kapasitas <= 0, tanggal fiktif, dan URL invalid',
      (tester) async {
        await tester.pumpWidget(wrapWithApp(const EventFormScreen()));

        expect(find.byType(Form), findsOneWidget);

        final submitButton = find.byKey(const Key('submit_event_button'));
        expect(submitButton, findsOneWidget);

        await tester.ensureVisible(submitButton);
        await tester.tap(submitButton);
        await tester.pump();

        expect(find.text('Judul acara wajib diisi.'), findsOneWidget);
        expect(find.text('Penyelenggara wajib diisi.'), findsOneWidget);
        expect(find.text('Lokasi acara wajib diisi.'), findsOneWidget);
        expect(find.text('Tanggal acara wajib diisi.'), findsOneWidget);
        expect(find.text('Deskripsi acara wajib diisi.'), findsOneWidget);

        await tester.enterText(find.byKey(const Key('field_title')), 'ab');
        await tester.enterText(find.byKey(const Key('field_capacity')), '0');
        await tester.enterText(
          find.byKey(const Key('field_event_date')),
          '2026-02-31',
        );
        await tester.enterText(
          find.byKey(const Key('field_registration_url')),
          'ftp://invalid-url',
        );

        await tester.ensureVisible(submitButton);
        await tester.tap(submitButton);
        await tester.pump();

        expect(find.text('Judul acara minimal 3 karakter.'), findsOneWidget);
        expect(
          find.text('Kapasitas harus berupa angka lebih dari 0.'),
          findsOneWidget,
        );
        expect(find.text('Tanggal kalender tidak valid.'), findsOneWidget);
        expect(
          find.text('Tautan registrasi harus diawali http:// atau https://.'),
          findsOneWidget,
        );
      },
    );

    testWidgets(
      'Pengguna tamu diarahkan ke LoginScreen saat menekan Simpan Acara',
      (tester) async {
        var postCalled = false;
        final deps = createMockDeps(
          handler: (request) async {
            if (request.method == 'POST' &&
                request.url.path == '/api/v1/events/') {
              postCalled = true;
            }
            return http.Response('[]', 200);
          },
        );

        await tester.pumpWidget(
          wrapWithApp(const EventFormScreen(), deps: deps),
        );

        await tester.enterText(
          find.byKey(const Key('field_title')),
          'Klinik Kode PBP',
        );
        await tester.enterText(
          find.byKey(const Key('field_organizer')),
          'Asdos PBP',
        );
        await tester.enterText(
          find.byKey(const Key('field_location')),
          'Lab 1102',
        );
        await tester.enterText(
          find.byKey(const Key('field_event_date')),
          '2026-12-20',
        );
        await tester.enterText(find.byKey(const Key('field_capacity')), '40');
        await tester.enterText(
          find.byKey(const Key('field_description')),
          'Latihan kuis persiapan Flutter dan DRF.',
        );

        final submitButton = find.byKey(const Key('submit_event_button'));
        await tester.ensureVisible(submitButton);
        await tester.tap(submitButton);
        await tester.pumpAndSettle();

        expect(postCalled, isFalse);
        expect(find.byType(LoginScreen), findsOneWidget);
      },
    );

    testWidgets(
      'Pengguna terautentikasi mengirim payload snake_case tanpa id dengan Token dan memunculkan dialog',
      (tester) async {
        Map<String, dynamic>? capturedPayload;
        String? capturedAuthHeader;

        final deps = await createLoggedInMockDeps(
          token: 'secret-token-99',
          handler: (request) async {
            if (request.method == 'POST' &&
                request.url.path == '/api/v1/events/') {
              capturedAuthHeader = request.headers['Authorization'];
              capturedPayload =
                  jsonDecode(request.body) as Map<String, dynamic>;
              return http.Response(
                jsonEncode(
                  sampleEventJson(
                    title: capturedPayload!['title'] as String,
                    organizer: capturedPayload!['organizer'] as String,
                    category: capturedPayload!['category'] as String,
                    location: capturedPayload!['location'] as String,
                    eventDate: capturedPayload!['event_date'] as String,
                    capacity: capturedPayload!['capacity'] as int,
                    description: capturedPayload!['description'] as String,
                    isFeatured: capturedPayload!['is_featured'] as bool,
                  ),
                ),
                201,
              );
            }
            return http.Response('[]', 200);
          },
        );

        await tester.pumpWidget(
          wrapWithApp(const EventFormScreen(), deps: deps),
        );

        await tester.enterText(
          find.byKey(const Key('field_title')),
          'Tech Talk Arsitektur Mobile',
        );
        await tester.enterText(
          find.byKey(const Key('field_organizer')),
          'HMD IK UI',
        );
        await tester.enterText(
          find.byKey(const Key('field_location')),
          'Auditorium Fasilkom UI',
        );
        await tester.enterText(
          find.byKey(const Key('field_event_date')),
          '2026-12-22',
        );
        await tester.enterText(find.byKey(const Key('field_capacity')), '90');
        await tester.enterText(
          find.byKey(const Key('field_description')),
          'Pembahasan arsitektur bersih untuk integrasi mobile dan REST API.',
        );

        final featuredSwitch = find.byKey(const Key('field_is_featured'));
        await tester.ensureVisible(featuredSwitch);
        await tester.tap(featuredSwitch);
        await tester.pump();

        final submitButton = find.byKey(const Key('submit_event_button'));
        await tester.ensureVisible(submitButton);
        await tester.tap(submitButton);
        await tester.pumpAndSettle();

        expect(capturedAuthHeader, 'Token secret-token-99');
        expect(capturedPayload, isNotNull);
        expect(capturedPayload!.containsKey('id'), isFalse);
        expect(capturedPayload!.containsKey('rsvp_count'), isFalse);
        expect(capturedPayload!['title'], 'Tech Talk Arsitektur Mobile');
        expect(capturedPayload!['event_date'], '2026-12-22');
        expect(capturedPayload!['capacity'], 90);
        expect(capturedPayload!['is_featured'], isTrue);
        expect(find.byType(AlertDialog), findsOneWidget);
        expect(find.text('Acara Berhasil Dibuat'), findsOneWidget);
      },
    );

    testWidgets(
      'Respons 401 saat submit membersihkan sesi AuthState dan mengarahkan ke LoginScreen',
      (tester) async {
        final deps = await createLoggedInMockDeps(
          token: 'expired-token',
          handler: (request) async {
            if (request.method == 'POST' &&
                request.url.path == '/api/v1/events/') {
              return http.Response(
                jsonEncode({'detail': 'Invalid token.'}),
                401,
              );
            }
            return http.Response('[]', 200);
          },
        );

        await tester.pumpWidget(
          wrapWithApp(const EventFormScreen(), deps: deps),
        );

        await tester.enterText(
          find.byKey(const Key('field_title')),
          'Sesi Token Kedaluwarsa',
        );
        await tester.enterText(
          find.byKey(const Key('field_organizer')),
          'Asdos PBP',
        );
        await tester.enterText(
          find.byKey(const Key('field_location')),
          'Lab 1102',
        );
        await tester.enterText(
          find.byKey(const Key('field_event_date')),
          '2026-12-22',
        );
        await tester.enterText(find.byKey(const Key('field_capacity')), '50');
        await tester.enterText(
          find.byKey(const Key('field_description')),
          'Menguji penanganan status 401 ketika token sudah dicabut.',
        );

        final submitButton = find.byKey(const Key('submit_event_button'));
        await tester.ensureVisible(submitButton);
        await tester.tap(submitButton);
        await tester.pumpAndSettle();

        expect(deps.authState.isLoggedIn, isFalse);
        expect(deps.authState.token, isNull);
        expect(find.byType(LoginScreen), findsOneWidget);
      },
    );
  });
}
