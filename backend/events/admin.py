from django.contrib import admin

from events.models import CampusEvent


@admin.register(CampusEvent)
class CampusEventAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "organizer", "event_date", "capacity", "owner", "is_featured")
    list_filter = ("category", "is_featured", "event_date")
    search_fields = ("title", "organizer", "location")
