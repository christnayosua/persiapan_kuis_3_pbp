// TODO: Tugas 4 — Tambahkan import 'package:json_annotation/json_annotation.dart',
// baris part 'campus_event.g.dart', anotasi @JsonSerializable(fieldRename: FieldRename.snake),
// serta @JsonKey(includeToJson: false) pada field milik server (id, ownerUsername, rsvpCount,
// isRsvped, createdAt), lalu jalankan `dart run build_runner build` dari direktori mobile/.

class CampusEvent {
  final String? id;
  final String title;
  final String organizer;
  final String category;
  final String location;
  final String eventDate;
  final int capacity;
  final String description;
  final String? registrationUrl;
  final bool isFeatured;
  final String ownerUsername;
  final int rsvpCount;
  final bool isRsvped;
  final String? createdAt;

  const CampusEvent({
    this.id,
    required this.title,
    required this.organizer,
    required this.category,
    required this.location,
    required this.eventDate,
    required this.capacity,
    required this.description,
    this.registrationUrl,
    this.isFeatured = false,
    this.ownerUsername = '',
    this.rsvpCount = 0,
    this.isRsvped = false,
    this.createdAt,
  });

  String get categoryLabel {
    // TODO: Tugas 4 — Kembalikan label kategori ('Workshop', 'Seminar', 'Asistensi', 'Kompetisi').
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan getter categoryLabel.',
    );
  }

  factory CampusEvent.fromJson(Map<String, dynamic> json) {
    // TODO: Tugas 4 — Hubungkan ke _$CampusEventFromJson(json) hasil build_runner.
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan CampusEvent.fromJson.',
    );
  }

  Map<String, dynamic> toJson() {
    // TODO: Tugas 4 — Hubungkan ke _$CampusEventToJson(this) hasil build_runner.
    throw UnimplementedError(
      'TODO: Tugas 4 - Implementasikan CampusEvent.toJson.',
    );
  }
}
