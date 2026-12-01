import 'dart:convert';

import 'package:http/http.dart' as http;
import 'package:pacil_event_hub/config/api_config.dart';
import 'package:pacil_event_hub/models/campus_event.dart';

class ApiException implements Exception {
  final int? statusCode;
  final String message;

  const ApiException(this.message, {this.statusCode});

  @override
  String toString() => 'ApiException($statusCode): $message';
}

class AuthTokenResult {
  final String token;
  final String username;

  const AuthTokenResult({required this.token, required this.username});
}

class RsvpResult {
  final bool isRsvped;
  final int rsvpCount;

  const RsvpResult({required this.isRsvped, required this.rsvpCount});
}

class ApiClient {
  final String baseUrl;
  final http.Client _httpClient;

  ApiClient({String? baseUrl, http.Client? httpClient})
    : baseUrl = (baseUrl ?? ApiConfig.baseUrl).replaceAll(RegExp(r'/$'), ''),
      _httpClient = httpClient ?? http.Client();

  Uri _buildUri(String path, [Map<String, String>? queryParameters]) {
    final normalizedPath = path.startsWith('/') ? path : '/$path';
    final uri = Uri.parse('$baseUrl$normalizedPath');
    if (queryParameters == null || queryParameters.isEmpty) {
      return uri;
    }
    return uri.replace(queryParameters: queryParameters);
  }

  Map<String, String> _headers({String? token, bool jsonBody = false}) {
    final headers = <String, String>{'Accept': 'application/json'};
    if (jsonBody) {
      headers['Content-Type'] = 'application/json; charset=UTF-8';
    }
    if (token != null && token.isNotEmpty) {
      headers['Authorization'] = 'Token $token';
    }
    return headers;
  }

  Future<List<CampusEvent>> fetchEvents({
    String? search,
    String? category,
    String? token,
  }) async {
    final query = <String, String>{};
    if (search != null && search.trim().isNotEmpty) {
      query['search'] = search.trim();
    }
    if (category != null &&
        category.trim().isNotEmpty &&
        category.trim().toLowerCase() != 'all') {
      query['category'] = category.trim().toLowerCase();
    }

    final response = await _httpClient.get(
      _buildUri('/api/v1/events/', query),
      headers: _headers(token: token),
    );

    if (response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Gagal memuat daftar acara (${response.statusCode}).',
        ),
        statusCode: response.statusCode,
      );
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! List) {
      throw const ApiException('Format respons daftar acara tidak valid.');
    }

    return decoded
        .whereType<Map<String, dynamic>>()
        .map(CampusEvent.fromJson)
        .toList();
  }

  Future<CampusEvent> createEvent(
    CampusEvent event, {
    required String token,
  }) async {
    final response = await _httpClient.post(
      _buildUri('/api/v1/events/'),
      headers: _headers(token: token, jsonBody: true),
      body: jsonEncode(event.toJson()),
    );

    if (response.statusCode != 201 && response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Gagal menyimpan acara (${response.statusCode}).',
        ),
        statusCode: response.statusCode,
      );
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! Map<String, dynamic>) {
      throw const ApiException('Format respons pembuatan acara tidak valid.');
    }
    return CampusEvent.fromJson(decoded);
  }

  Future<RsvpResult> toggleRsvp(String eventId, {required String token}) async {
    final response = await _httpClient.post(
      _buildUri('/api/v1/events/$eventId/rsvp/'),
      headers: _headers(token: token),
    );

    if (response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Gagal memperbarui status RSVP (${response.statusCode}).',
        ),
        statusCode: response.statusCode,
      );
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! Map<String, dynamic>) {
      throw const ApiException('Format respons RSVP tidak valid.');
    }

    return RsvpResult(
      isRsvped: decoded['is_rsvped'] as bool? ?? false,
      rsvpCount: (decoded['rsvp_count'] as num?)?.toInt() ?? 0,
    );
  }

  Future<AuthTokenResult> obtainToken({
    required String username,
    required String password,
  }) async {
    final response = await _httpClient.post(
      _buildUri('/api/v1/auth/token/'),
      headers: _headers(jsonBody: true),
      body: jsonEncode({'username': username, 'password': password}),
    );

    if (response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Username atau password tidak valid.',
        ),
        statusCode: response.statusCode,
      );
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! Map<String, dynamic> ||
        decoded['token'] is! String ||
        decoded['username'] is! String) {
      throw const ApiException('Respons autentikasi dari server tidak valid.');
    }

    return AuthTokenResult(
      token: decoded['token'] as String,
      username: decoded['username'] as String,
    );
  }

  Future<void> logout({required String token}) async {
    final response = await _httpClient.post(
      _buildUri('/api/v1/auth/logout/'),
      headers: _headers(token: token),
    );

    if (response.statusCode != 204 && response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Gagal mencabut token sesi (${response.statusCode}).',
        ),
        statusCode: response.statusCode,
      );
    }
  }

  String _extractErrorMessage(String body, {required String fallback}) {
    if (body.trim().isEmpty) {
      return fallback;
    }
    try {
      final decoded = jsonDecode(body);
      if (decoded is Map<String, dynamic>) {
        final detail = decoded['detail'];
        if (detail is String && detail.isNotEmpty) {
          return detail;
        }
        for (final entry in decoded.entries) {
          final value = entry.value;
          if (value is List && value.isNotEmpty) {
            return '${entry.key}: ${value.first}';
          }
          if (value is String && value.isNotEmpty) {
            return '${entry.key}: $value';
          }
        }
      }
    } on FormatException {
      return fallback;
    }
    return fallback;
  }
}
