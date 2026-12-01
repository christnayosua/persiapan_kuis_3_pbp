from typing import Any

from django.contrib.auth.models import User
from django.utils.html import strip_tags
from rest_framework import serializers

from events.models import CampusEvent


class CampusEventSerializer(serializers.ModelSerializer):
    """Serializer eksplisit untuk model CampusEvent dengan sanitasi HTML dan metrik RSVP."""

    owner_username = serializers.CharField(source="owner.username", read_only=True)
    rsvp_count = serializers.SerializerMethodField()
    is_rsvped = serializers.SerializerMethodField()

    class Meta:
        model = CampusEvent
        fields = [
            "id",
            "title",
            "organizer",
            "category",
            "location",
            "event_date",
            "capacity",
            "description",
            "registration_url",
            "is_featured",
            "owner_username",
            "rsvp_count",
            "is_rsvped",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "owner_username",
            "rsvp_count",
            "is_rsvped",
            "created_at",
        ]

    def to_internal_value(self, data: Any) -> dict[str, Any]:
        if isinstance(data, dict) and isinstance(data.get("registration_url"), str):
            if not data["registration_url"].strip():
                mutable = dict(data)
                mutable["registration_url"] = None
                data = mutable
        return super().to_internal_value(data)

    def get_rsvp_count(self, obj: CampusEvent) -> int:
        return obj.rsvped_by.count()

    def get_is_rsvped(self, obj: CampusEvent) -> bool:
        request = self.context.get("request")
        if not request or not request.user.is_authenticated:
            return False
        return any(user.pk == request.user.pk for user in obj.rsvped_by.all())

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        errors: dict[str, str] = {}
        text_fields = ["title", "organizer", "location", "description"]

        for field in text_fields:
            if field in attrs and isinstance(attrs[field], str):
                cleaned = strip_tags(attrs[field]).strip()
                attrs[field] = cleaned

        title = attrs.get("title")
        if title is not None and len(title) < 3:
            errors["title"] = "Judul acara minimal terdiri dari 3 karakter."

        organizer = attrs.get("organizer")
        if organizer is not None and not organizer:
            errors["organizer"] = "Penyelenggara tidak boleh kosong."

        location = attrs.get("location")
        if location is not None and not location:
            errors["location"] = "Lokasi acara tidak boleh kosong."

        description = attrs.get("description")
        if description is not None and len(description) < 10:
            errors["description"] = "Deskripsi acara minimal terdiri dari 10 karakter."

        capacity = attrs.get("capacity")
        if capacity is not None and capacity < 1:
            errors["capacity"] = "Kapasitas peserta minimal bernilai 1."

        if errors:
            raise serializers.ValidationError(errors)

        return attrs


class RegisterSerializer(serializers.Serializer):
    """Serializer registrasi akun baru untuk konsumsi endpoint token mobile."""

    username = serializers.CharField(min_length=3, max_length=150)
    password = serializers.CharField(min_length=6, write_only=True)

    def validate_username(self, value: str) -> str:
        cleaned = strip_tags(value).strip()
        if len(cleaned) < 3:
            raise serializers.ValidationError("Username minimal terdiri dari 3 karakter.")
        if User.objects.filter(username=cleaned).exists():
            raise serializers.ValidationError("Username sudah terdaftar.")
        return cleaned

    def create(self, validated_data: dict[str, Any]) -> User:
        return User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
        )
