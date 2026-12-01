import 'package:flutter_test/flutter_test.dart';

void main() {
  group('Pengujian Mandiri Mahasiswa', () {
    test(
      'CampusEvent.fromJson menangani field opsional bernilai null dengan aman',
      () {
        // TODO: Tugas 5 — Uji deserialisasi CampusEvent.fromJson dengan registration_url bernilai null.
        fail('TODO: Tugas 5 - Lengkapi unit test CampusEvent.fromJson.');
      },
    );

    testWidgets(
      'EventFormScreen menampilkan pesan validasi saat form kosong dikirim',
      (tester) async {
        // TODO: Tugas 5 — Bungkus EventFormScreen dengan MultiProvider, tekan submit_event_button tanpa input,
        // lalu verifikasi pesan validasi muncul.
        fail('TODO: Tugas 5 - Lengkapi widget test validasi EventFormScreen.');
      },
    );
  });
}
