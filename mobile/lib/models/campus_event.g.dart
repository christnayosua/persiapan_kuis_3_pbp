// GENERATED CODE - DO NOT MODIFY BY HAND

part of 'campus_event.dart';

// **************************************************************************
// JsonSerializableGenerator
// **************************************************************************

CampusEvent _$CampusEventFromJson(Map<String, dynamic> json) => CampusEvent(
  id: json['id'] as String?,
  title: json['title'] as String,
  organizer: json['organizer'] as String,
  category: json['category'] as String,
  location: json['location'] as String,
  eventDate: json['event_date'] as String,
  capacity: (json['capacity'] as num).toInt(),
  description: json['description'] as String,
  registrationUrl: json['registration_url'] as String?,
  isFeatured: json['is_featured'] as bool? ?? false,
  ownerUsername: json['owner_username'] as String? ?? '',
  rsvpCount: (json['rsvp_count'] as num?)?.toInt() ?? 0,
  isRsvped: json['is_rsvped'] as bool? ?? false,
  createdAt: json['created_at'] as String?,
);

Map<String, dynamic> _$CampusEventToJson(CampusEvent instance) =>
    <String, dynamic>{
      'title': instance.title,
      'organizer': instance.organizer,
      'category': instance.category,
      'location': instance.location,
      'event_date': instance.eventDate,
      'capacity': instance.capacity,
      'description': instance.description,
      'registration_url': instance.registrationUrl,
      'is_featured': instance.isFeatured,
    };
