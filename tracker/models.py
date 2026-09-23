import uuid
from django.db import models

# ==============================================================================
# TUGAS 1 (20 Poin): Implementasi Model StudyLog
# ==============================================================================
# Spesifikasi Field:
# 1. id            : UUIDField sebagai primary key, default uuid.uuid4, editable=False
# 2. subject       : CharField dengan max_length=100 (Nama mata kuliah, misal: 'PBP')
# 3. topic         : CharField dengan max_length=200 (Topik bahasan, misal: 'Django MVT')
# 4. notes         : TextField (Catatan reflektif/rangkuman materi)
# 5. reference_url : URLField opsional (blank=True, null=True) untuk link dokumentasi
# 6. difficulty    : IntegerField dengan default=3 (Skala kesulitan 1 s.d. 5)
# 7. upvotes       : PositiveIntegerField dengan default=0 (Jumlah apresiasi)
# 8. created_at    : DateTimeField dengan auto_now_add=True
#
# Spesifikasi Method & Properti:
# - __str__(self)            : Mengembalikan string format: "{subject} - {topic}"
# - @property is_challenging : Mengembalikan True jika difficulty >= 4, selain itu False
# - increment_upvotes(self)  : Menambah self.upvotes sebesar 1 dan menyimpan perubahan
# ==============================================================================

class StudyLog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    subject = models.CharField(max_length=100)
    topic = models.CharField(max_length=200)
    notes = models.TextField()
    reference_url = models.URLField(blank=True, null=True)
    difficulty = models.IntegerField(default=3)
    upvotes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subject} - {self.topic}"

    @property
    def is_challenging(self):
        return self.difficulty >= 4

    def increment_upvotes(self):
        self.upvotes += 1
        self.save()
