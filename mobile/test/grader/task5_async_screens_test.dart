import 'dart:async';
import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:pacil_event_hub/screens/event_detail_screen.dart';
import 'package:pacil_event_hub/screens/event_list_screen.dart';
import 'package:pacil_event_hub/screens/login_screen.dart';

import 'test_helpers.dart';

void main() {
  group('Tugas 5: FutureBuilder, Error/Retry, Search, & RSVP Integration', () {
    testWidgets(
      'EventListScreen menampilkan indikator loading lalu daftar acara dalam RefreshIndicator',
      (tester) async {
        final completer = Completer<http.Response>();
        final deps = createMockDeps(handler: (_) => completer.future);

        await tester.pumpWidget(
          wrapWithApp(const EventListScreen(), deps: deps),
        );

        expect(find.byType(CircularProgressIndicator), findsOneWidget);

        completer.complete(
          http.Response(
            jsonEncode([sampleEventJson(title: 'Seminar Arsitektur Cloud')]),
            200,
          ),
        );
        await tester.pumpAndSettle();

        expect(find.byType(RefreshIndicator), findsOneWidget);
        expect(find.text('Seminar Arsitektur Cloud'), findsOneWidget);

        await tester.tap(find.text('Seminar Arsitektur Cloud'));
        await tester.pumpAndSettle();

        expect(find.byType(EventDetailScreen), findsOneWidget);
      },
    );

    testWidgets(
      'EventListScreen menampilkan tombol Coba Lagi saat gagal lalu memulihkan data',
      (tester) async {
        var attempt = 0;
        final deps = createMockDeps(
          handler: (_) async {
            attempt++;
            if (attempt == 1) {
              return http.Response(
                jsonEncode({'detail': 'Server sedang sibuk'}),
                500,
              );
            }
            return http.Response(
              jsonEncode([sampleEventJson(title: 'Workshop Pulih')]),
              200,
            );
          },
        );

        await tester.pumpWidget(
          wrapWithApp(const EventListScreen(), deps: deps),
        );
        await tester.pumpAndSettle();

        expect(find.text('Server sedang sibuk'), findsOneWidget);
        expect(find.byKey(const Key('retry_button')), findsOneWidget);

        await tester.tap(find.byKey(const Key('retry_button')));
        await tester.pumpAndSettle();

        expect(find.text('Workshop Pulih'), findsOneWidget);
      },
    );

    testWidgets(
      'EventListScreen menangani empty state dan memfilter lewat search_events_field',
      (tester) async {
        final requestedSearches = <String?>[];
        final deps = createMockDeps(
          handler: (request) async {
            final search = request.url.queryParameters['search'];
            requestedSearches.add(search);
            if (search == 'Kosong') {
              return http.Response('[]', 200);
            }
            return http.Response(
              jsonEncode([sampleEventJson(title: 'Asistensi PBP')]),
              200,
            );
          },
        );

        await tester.pumpWidget(
          wrapWithApp(const EventListScreen(), deps: deps),
        );
        await tester.pumpAndSettle();

        expect(find.text('Asistensi PBP'), findsOneWidget);

        await tester.enterText(
          find.byKey(const Key('search_events_field')),
          'Kosong',
        );
        await tester.pumpAndSettle();

        expect(requestedSearches, contains('Kosong'));
        expect(find.text('Belum ada acara yang ditemukan.'), findsOneWidget);
      },
    );

    testWidgets(
      'EventDetailScreen mengarahkan tamu ke LoginScreen saat menekan RSVP',
      (tester) async {
        final guestDeps = createMockDeps();
        final event = sampleEvent(rsvpCount: 5, isRsvped: false);

        await tester.pumpWidget(
          wrapWithApp(EventDetailScreen(event: event), deps: guestDeps),
        );

        final rsvpBtn = find.byKey(const Key('rsvp_button'));
        await tester.ensureVisible(rsvpBtn);
        await tester.tap(rsvpBtn);
        await tester.pumpAndSettle();

        expect(find.byType(LoginScreen), findsOneWidget);
      },
    );

    testWidgets(
      'EventDetailScreen memproses toggle RSVP saat pengguna sudah login',
      (tester) async {
        final event = sampleEvent(rsvpCount: 5, isRsvped: false);
        final loggedInDeps = await createLoggedInMockDeps(
          token: 'rsvp-token',
          handler: (request) async {
            if (request.method == 'POST' &&
                request.url.path.endsWith('/rsvp/')) {
              return http.Response(
                jsonEncode({
                  'event_id': event.id,
                  'is_rsvped': true,
                  'rsvp_count': 6,
                }),
                200,
              );
            }
            return http.Response('[]', 200);
          },
        );

        await tester.pumpWidget(
          wrapWithApp(EventDetailScreen(event: event), deps: loggedInDeps),
        );

        final rsvpBtn = find.byKey(const Key('rsvp_button'));
        await tester.ensureVisible(rsvpBtn);
        await tester.tap(rsvpBtn);
        await tester.pumpAndSettle();

        expect(find.text('6 / 80 peserta'), findsOneWidget);
        expect(find.text('Batalkan RSVP'), findsOneWidget);
      },
    );

    testWidgets(
      'EventDetailScreen membersihkan sesi dan membuka LoginScreen saat RSVP menerima 401',
      (tester) async {
        final event = sampleEvent(rsvpCount: 5, isRsvped: false);
        final loggedInDeps = await createLoggedInMockDeps(
          token: 'expired-rsvp-token',
          handler: (request) async {
            if (request.method == 'POST' &&
                request.url.path.endsWith('/rsvp/')) {
              return http.Response(
                jsonEncode({'detail': 'Invalid token.'}),
                401,
              );
            }
            return http.Response('[]', 200);
          },
        );

        await tester.pumpWidget(
          wrapWithApp(EventDetailScreen(event: event), deps: loggedInDeps),
        );

        final rsvpBtn = find.byKey(const Key('rsvp_button'));
        await tester.ensureVisible(rsvpBtn);
        await tester.tap(rsvpBtn);
        await tester.pumpAndSettle();

        expect(loggedInDeps.authState.isLoggedIn, isFalse);
        expect(find.byType(LoginScreen), findsOneWidget);
      },
    );
  });
}
