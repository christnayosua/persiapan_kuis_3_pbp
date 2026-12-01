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
  final http.Client httpClient;

  ApiClient({String? baseUrl, http.Client? httpClient})
    : baseUrl = (baseUrl ?? ApiConfig.baseUrl).replaceAll(RegExp(r'/$'), ''),
      httpClient = httpClient ?? http.Client();

  Future<List<CampusEvent>> fetchEvents({
    String? search,
    String? category,
    String? token,
  }) async {
    // TODO: Tugas 4 — Kirim GET /api/v1/events/ dengan query ?search= & ?category= (abaikan jika 'all')
    // serta header Authorization bila token tersedia. Lempar ApiException jika status != 200.
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan ApiClient.fetchEvents.',
    );
  }

  Future<CampusEvent> createEvent(
    CampusEvent event, {
    required String token,
  }) async {
    // TODO: Tugas 4 — Kirim POST /api/v1/events/ berisi jsonEncode(event.toJson()) dengan header
    // Content-Type JSON dan Authorization: Token <token>. Kembalikan CampusEvent pada status 201.
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan ApiClient.createEvent.',
    );
  }

  Future<RsvpResult> toggleRsvp(String eventId, {required String token}) async {
    // TODO: Tugas 4 — Kirim POST /api/v1/events/$eventId/rsvp/ dengan header Token
    // dan kembalikan RsvpResult(isRsvped, rsvpCount).
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan ApiClient.toggleRsvp.',
    );
  }

  Future<AuthTokenResult> obtainToken({
    required String username,
    required String password,
  }) async {
    // TODO: Tugas 4 — Kirim POST /api/v1/auth/token/ berisi username & password.
    // Kembalikan AuthTokenResult pada status 200 atau lempar ApiException jika gagal.
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan ApiClient.obtainToken.',
    );
  }

  Future<void> logout({required String token}) async {
    // TODO: Tugas 4 — Kirim POST /api/v1/auth/logout/ dengan header Authorization: Token <token>
    // untuk mencabut token sesi aktif di server (204 No Content).
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan ApiClient.logout.',
    );
  }
}
