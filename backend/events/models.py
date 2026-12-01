import uuid
from django.contrib.auth.models import User
from django.db import models


class CampusEvent(models.Model):
    """Model agenda kegiatan kemahasiswaan & akademik di lingkungan Fasilkom UI."""

    CATEGORY_CHOICES = [
        ("workshop", "Workshop"),
        ("seminar", "Seminar"),
        ("asistensi", "Asistensi"),
        ("kompetisi", "Kompetisi"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=150)
    organizer = models.CharField(max_length=120)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="workshop",
    )
    location = models.CharField(max_length=150)
    event_date = models.DateField()
    capacity = models.PositiveIntegerField(default=50)
    description = models.TextField()
    registration_url = models.URLField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="campus_events",
    )
    rsvped_by = models.ManyToManyField(
        User,
        related_name="rsvped_events",
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["event_date", "-created_at"]

    def __str__(self) -> str:
        return f"{self.title} ({self.get_category_display()})"
