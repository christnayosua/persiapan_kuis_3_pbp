import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

class TestDeps {
  final ApiClient apiClient;
  final AuthState authState;

  const TestDeps({required this.apiClient, required this.authState});
}

Map<String, dynamic> sampleEventJson({
  String id = '11111111-1111-4111-8111-111111111111',
  String title = 'Asistensi Kuis 3 PBP: Flutter & DRF',
  String organizer = 'Tim Asdos PBP Fasilkom UI',
  String category = 'asistensi',
  String location = 'Lab 1102 Gedung Baru Fasilkom UI',
  String eventDate = '2026-12-05',
  int capacity = 80,
  String description =
      'Pembahasan integrasi Flutter dengan DRF dan autentikasi Token.',
  String? registrationUrl = 'https://pbp.cs.ui.ac.id/',
  bool isFeatured = true,
  String ownerUsername = 'burhan',
  int rsvpCount = 12,
  bool isRsvped = false,
  String? createdAt = '2026-12-01T08:00:00Z',
}) {
  return <String, dynamic>{
    'id': id,
    'title': title,
    'organizer': organizer,
    'category': category,
    'location': location,
    'event_date': eventDate,
    'capacity': capacity,
    'description': description,
    'registration_url': registrationUrl,
    'is_featured': isFeatured,
    'owner_username': ownerUsername,
    'rsvp_count': rsvpCount,
    'is_rsvped': isRsvped,
    'created_at': createdAt,
  };
}

CampusEvent sampleEvent({
  String id = '11111111-1111-4111-8111-111111111111',
  String title = 'Asistensi Kuis 3 PBP: Flutter & DRF',
  String organizer = 'Tim Asdos PBP Fasilkom UI',
  String category = 'asistensi',
  String location = 'Lab 1102 Gedung Baru Fasilkom UI',
  String eventDate = '2026-12-05',
  int capacity = 80,
  String description =
      'Pembahasan integrasi Flutter dengan DRF dan autentikasi Token.',
  String? registrationUrl = 'https://pbp.cs.ui.ac.id/',
  bool isFeatured = true,
  String ownerUsername = 'burhan',
  int rsvpCount = 12,
  bool isRsvped = false,
}) {
  return CampusEvent(
    id: id,
    title: title,
    organizer: organizer,
    category: category,
    location: location,
    eventDate: eventDate,
    capacity: capacity,
    description: description,
    registrationUrl: registrationUrl,
    isFeatured: isFeatured,
    ownerUsername: ownerUsername,
    rsvpCount: rsvpCount,
    isRsvped: isRsvped,
    createdAt: '2026-12-01T08:00:00Z',
  );
}

TestDeps createMockDeps({
  MockClientHandler? handler,
  String? initialToken,
  String? initialUsername,
}) {
  final client = MockClient(
    handler ??
        (http.Request request) async {
          if (request.method == 'POST' &&
              request.url.path == '/api/v1/auth/logout/') {
            return http.Response('', 204);
          }
          return http.Response(jsonEncode([sampleEventJson()]), 200);
        },
  );
  final apiClient = ApiClient(baseUrl: 'http://test.local', httpClient: client);
  final authState = AuthState(
    apiClient,
    initialToken: initialToken,
    initialUsername: initialUsername,
  );
  return TestDeps(apiClient: apiClient, authState: authState);
}

Future<TestDeps> createLoggedInMockDeps({
  required MockClientHandler handler,
  String username = 'burhan',
  String token = 'token-demo-123',
}) async {
  final client = MockClient((http.Request request) async {
    if (request.url.path == '/api/v1/auth/token/') {
      return http.Response(
        jsonEncode({'token': token, 'username': username}),
        200,
      );
    }
    if (request.url.path == '/api/v1/auth/logout/') {
      return http.Response('', 204);
    }
    return handler(request);
  });

  final apiClient = ApiClient(baseUrl: 'http://test.local', httpClient: client);
  final authState = AuthState(apiClient);
  await authState.login(username: username, password: 'pbp2026!');
  return TestDeps(apiClient: apiClient, authState: authState);
}

Widget wrapWithApp(Widget child, {TestDeps? deps}) {
  final resolved = deps ?? createMockDeps();
  return MultiProvider(
    providers: [
      Provider<ApiClient>.value(value: resolved.apiClient),
      ChangeNotifierProvider<AuthState>.value(value: resolved.authState),
    ],
    child: MaterialApp(home: child),
  );
}
