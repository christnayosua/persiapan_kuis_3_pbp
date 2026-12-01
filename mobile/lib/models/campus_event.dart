import 'package:json_annotation/json_annotation.dart';

part 'campus_event.g.dart';

@JsonSerializable(fieldRename: FieldRename.snake)
class CampusEvent {
  @JsonKey(includeToJson: false)
  final String? id;

  final String title;
  final String organizer;
  final String category;
  final String location;
  final String eventDate;
  final int capacity;
  final String description;
  final String? registrationUrl;

  @JsonKey(defaultValue: false)
  final bool isFeatured;

  @JsonKey(defaultValue: '', includeToJson: false)
  final String ownerUsername;

  @JsonKey(defaultValue: 0, includeToJson: false)
  final int rsvpCount;

  @JsonKey(defaultValue: false, includeToJson: false)
  final bool isRsvped;

  @JsonKey(includeToJson: false)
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
    switch (category.toLowerCase()) {
      case 'workshop':
        return 'Workshop';
      case 'seminar':
        return 'Seminar';
      case 'asistensi':
        return 'Asistensi';
      case 'kompetisi':
        return 'Kompetisi';
      default:
        return category.isEmpty
            ? 'Umum'
            : '${category[0].toUpperCase()}${category.substring(1)}';
    }
  }

  factory CampusEvent.fromJson(Map<String, dynamic> json) =>
      _$CampusEventFromJson(json);

  Map<String, dynamic> toJson() => _$CampusEventToJson(this);
}
