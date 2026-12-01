import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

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
  String ownerUsername = 'asdos',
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
  String ownerUsername = 'asdos',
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

AuthState createMockAuthState({
  MockClientHandler? handler,
}) {
  final client = MockClient(
    handler ??
        (http.Request request) async {
          return http.Response(jsonEncode([sampleEventJson()]), 200);
        },
  );
  return AuthState(
    apiClient: ApiClient(baseUrl: 'http://test.local', httpClient: client),
  );
}

Future<AuthState> createLoggedInMockAuthState({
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
    return handler(request);
  });

  final auth = AuthState(
    apiClient: ApiClient(baseUrl: 'http://test.local', httpClient: client),
  );
  await auth.login(username: username, password: 'pbp2026!');
  return auth;
}

Widget wrapWithApp(Widget child, {AuthState? authState}) {
  final auth = authState ?? createMockAuthState();
  return ChangeNotifierProvider<AuthState>.value(
    value: auth,
    child: MaterialApp(home: child),
  );
}
