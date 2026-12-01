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
    test(
      'CampusEvent fromJson & toJson memetakan snake_case dan mengecualikan field read-only saat toJson',
      () {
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
        expect(event.ownerUsername, 'burhan');
        expect(event.rsvpCount, 18);
        expect(event.isRsvped, isTrue);
        expect(event.categoryLabel, 'Asistensi');

        final serialized = event.toJson();
        expect(serialized['event_date'], '2026-12-05');
        expect(serialized['is_featured'], isTrue);
        expect(serialized.containsKey('id'), isFalse);
        expect(serialized.containsKey('owner_username'), isFalse);
        expect(serialized.containsKey('rsvp_count'), isFalse);
        expect(serialized.containsKey('is_rsvped'), isFalse);
        expect(serialized.containsKey('created_at'), isFalse);
      },
    );

    test(
      'ApiClient mendukung GET filter, POST createEvent(CampusEvent), toggleRsvp, obtainToken, dan logout',
      () async {
        var logoutCalled = false;
        final client = MockClient((http.Request request) async {
          if (request.method == 'GET' &&
              request.url.path == '/api/v1/events/') {
            expect(request.url.queryParameters['search'], 'Flutter');
            expect(request.url.queryParameters['category'], 'workshop');
            return http.Response(jsonEncode([sampleEventJson()]), 200);
          }

          if (request.method == 'POST' &&
              request.url.path == '/api/v1/events/') {
            expect(request.headers['Authorization'], 'Token abc-123');
            final decoded = jsonDecode(request.body) as Map<String, dynamic>;
            expect(decoded.containsKey('id'), isFalse);
            expect(decoded['title'], 'Acara Baru');
            return http.Response(
              jsonEncode(sampleEventJson(title: 'Acara Baru')),
              201,
            );
          }

          if (request.method == 'POST' &&
              request.url.path == '/api/v1/events/evt-1/rsvp/') {
            expect(request.headers['Authorization'], 'Token abc-123');
            return http.Response(
              jsonEncode({
                'event_id': 'evt-1',
                'is_rsvped': true,
                'rsvp_count': 7,
              }),
              200,
            );
          }

          if (request.method == 'POST' &&
              request.url.path == '/api/v1/auth/token/') {
            final body = jsonDecode(request.body) as Map<String, dynamic>;
            if (body['username'] == 'burhan' &&
                body['password'] == 'pbp2026!') {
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

          if (request.method == 'POST' &&
              request.url.path == '/api/v1/auth/logout/') {
            expect(request.headers['Authorization'], 'Token abc-123');
            logoutCalled = true;
            return http.Response('', 204);
          }

          return http.Response('Not found', 404);
        });

        final api = ApiClient(baseUrl: 'http://test.local', httpClient: client);

        final list = await api.fetchEvents(
          search: 'Flutter',
          category: 'workshop',
        );
        expect(list, hasLength(1));

        final created = await api.createEvent(
          sampleEvent(title: 'Acara Baru'),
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

        await api.logout(token: 'abc-123');
        expect(logoutCalled, isTrue);

        expect(
          () => api.obtainToken(username: 'burhan', password: 'salah'),
          throwsA(isA<ApiException>()),
        );
      },
    );

    testWidgets(
      'AuthState & LoginScreen mengelola login serta pencabutan token saat logout',
      (tester) async {
        var logoutHit = 0;
        final client = MockClient((request) async {
          if (request.url.path == '/api/v1/auth/token/') {
            final body = jsonDecode(request.body) as Map<String, dynamic>;
            if (body['username'] == 'burhan' &&
                body['password'] == 'pbp2026!') {
              return http.Response(
                jsonEncode({'token': 'tok-xyz', 'username': 'burhan'}),
                200,
              );
            }
            return http.Response(
              jsonEncode({'detail': 'Username atau password tidak valid.'}),
              400,
            );
          }
          if (request.url.path == '/api/v1/auth/logout/') {
            logoutHit++;
            return http.Response('', 401);
          }
          return http.Response('[]', 200);
        });

        final api = ApiClient(baseUrl: 'http://test.local', httpClient: client);
        final auth = AuthState(api);
        var notifyCount = 0;
        auth.addListener(() => notifyCount++);

        await tester.pumpWidget(
          wrapWithApp(
            const LoginScreen(),
            deps: TestDeps(apiClient: api, authState: auth),
          ),
        );

        await tester.enterText(
          find.byKey(const Key('login_username')),
          'burhan',
        );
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

        await auth.logout();
        expect(logoutHit, 1);
        expect(auth.isLoggedIn, isFalse);
        expect(auth.token, isNull);
        expect(notifyCount, 2);
      },
    );
  });
}
