import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/screens/login_screen.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';

import 'test_helpers.dart';

void main() {
  group('Tugas 4: JSON Model, ApiClient, dan Token Authentication', () {
    test('CampusEvent fromJson & toJson memetakan field snake_case dengan akurat', () {
      final json = sampleEventJson(
        registrationUrl: null,
        isFeatured: true,
        rsvpCount: 18,
        isRsvped: true,
      );

      final event = CampusEvent.fromJson(json);
      expect(event.id, '11111111-1111-4111-8111-111111111111');
      expect(event.eventDate, '2026-12-05');
      expect(event.registrationUrl, isNull);
      expect(event.isFeatured, isTrue);
      expect(event.ownerUsername, 'asdos');
      expect(event.rsvpCount, 18);
      expect(event.isRsvped, isTrue);
      expect(event.categoryLabel, 'Asistensi');

      final serialized = event.toJson();
      expect(serialized['event_date'], '2026-12-05');
      expect(serialized['owner_username'], 'asdos');
      expect(serialized['rsvp_count'], 18);
    });

    test('ApiClient mendukung GET filter, POST createEvent, toggleRsvp, dan obtainToken', () async {
      final client = MockClient((http.Request request) async {
        if (request.method == 'GET' && request.url.path == '/api/v1/events/') {
          expect(request.url.queryParameters['search'], 'Flutter');
          expect(request.url.queryParameters['category'], 'workshop');
          return http.Response(jsonEncode([sampleEventJson()]), 200);
        }

        if (request.method == 'POST' && request.url.path == '/api/v1/events/') {
          expect(request.headers['Authorization'], 'Token abc-123');
          return http.Response(
            jsonEncode(sampleEventJson(title: 'Acara Baru')),
            201,
          );
        }

        if (request.method == 'POST' &&
            request.url.path == '/api/v1/events/evt-1/rsvp/') {
          expect(request.headers['Authorization'], 'Token abc-123');
          return http.Response(
            jsonEncode({'event_id': 'evt-1', 'is_rsvped': true, 'rsvp_count': 7}),
            200,
          );
        }

        if (request.method == 'POST' &&
            request.url.path == '/api/v1/auth/token/') {
          final body = jsonDecode(request.body) as Map<String, dynamic>;
          if (body['username'] == 'burhan' && body['password'] == 'pbp2026!') {
            return http.Response(
              jsonEncode({'token': 'abc-123', 'username': 'burhan'}),
              200,
            );
          }
          return http.Response(
            jsonEncode({'detail': 'Username atau password tidak valid.'}),
            400,
          );
        }

        return http.Response('Not found', 404);
      });

      final api = ApiClient(baseUrl: 'http://test.local', httpClient: client);

      final list = await api.fetchEvents(search: 'Flutter', category: 'workshop');
      expect(list, hasLength(1));

      final created = await api.createEvent(
        {'title': 'Acara Baru'},
        token: 'abc-123',
      );
      expect(created.title, 'Acara Baru');

      final rsvp = await api.toggleRsvp('evt-1', token: 'abc-123');
      expect(rsvp.isRsvped, isTrue);
      expect(rsvp.rsvpCount, 7);

      final authRes = await api.obtainToken(
        username: 'burhan',
        password: 'pbp2026!',
      );
      expect(authRes.token, 'abc-123');
      expect(authRes.username, 'burhan');

      expect(
        () => api.obtainToken(username: 'burhan', password: 'salah'),
        throwsA(isA<ApiException>()),
      );
    });

    testWidgets('AuthState & LoginScreen mengelola login dan logout dengan benar', (
      tester,
    ) async {
      final client = MockClient((request) async {
        final body = jsonDecode(request.body) as Map<String, dynamic>;
        if (body['username'] == 'burhan' && body['password'] == 'pbp2026!') {
          return http.Response(
            jsonEncode({'token': 'tok-xyz', 'username': 'burhan'}),
            200,
          );
        }
        return http.Response(
          jsonEncode({'detail': 'Username atau password tidak valid.'}),
          400,
        );
      });

      final auth = AuthState(
        apiClient: ApiClient(baseUrl: 'http://test.local', httpClient: client),
      );
      var notifyCount = 0;
      auth.addListener(() => notifyCount++);

      await tester.pumpWidget(wrapWithApp(const LoginScreen(), authState: auth));

      await tester.enterText(find.byKey(const Key('login_username')), 'burhan');
      await tester.enterText(
        find.byKey(const Key('login_password')),
        'pbp2026!',
      );
      await tester.tap(find.byKey(const Key('login_submit_button')));
      await tester.pumpAndSettle();

      expect(auth.isLoggedIn, isTrue);
      expect(auth.token, 'tok-xyz');
      expect(auth.username, 'burhan');
      expect(notifyCount, 1);

      auth.logout();
      expect(auth.isLoggedIn, isFalse);
      expect(auth.token, isNull);
      expect(notifyCount, 2);
    });
  });
}
