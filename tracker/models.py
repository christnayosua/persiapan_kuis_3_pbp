from django.db import models

# ==============================================================================
# TUGAS 1 (20 Poin): Implementasi Model StudyLog
# ==============================================================================
# Halo! Di berkas ini, kamu diminta mendefinisikan model `StudyLog` untuk
# mencatat sesi belajar kuliah Burhan.
#
# Spesifikasi Field yang Wajib Dibuat:
# 1. subject     : CharField dengan max_length=100 (Nama mata kuliah, misal: 'PBP')
# 2. topic       : CharField dengan max_length=200 (Topik bahasan, misal: 'Django MVT')
# 3. notes       : TextField (Catatan reflektif/rangkuman materi)
# 4. difficulty  : IntegerField dengan default=3 (Skala kesulitan 1 s.d. 5)
# 5. created_at  : DateTimeField dengan auto_now_add=True
#
# Spesifikasi Method & Properti:
# - __str__(self)            : Mengembalikan string format: "{subject} - {topic}"
# - @property is_challenging : Mengembalikan True jika difficulty >= 4, selain itu False
# ==============================================================================

# SOLUSI LENGKAP: Definisi Model StudyLog
class StudyLog(models.Model):
    subject = models.CharField(max_length=100)
    topic = models.CharField(max_length=200)
    notes = models.TextField()
    difficulty = models.IntegerField(default=3)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subject} - {self.topic}"

    @property
    def is_challenging(self):
        return self.difficulty >= 4
