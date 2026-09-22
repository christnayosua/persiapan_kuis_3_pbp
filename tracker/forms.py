from django import forms
from tracker.models import StudyLog

# ==============================================================================
# TUGAS 2 (20 Poin - Bagian A): Form Input Data Menggunakan ModelForm
# ==============================================================================
# Di Tutorial 03, kita sudah belajar bahwa ModelForm mempermudah pembuatan form
# HTML yang terikat langsung ke model Django.
#
# Spesifikasi:
# 1. Buat kelas form bernama `StudyLogForm` yang merupakan turunan dari `forms.ModelForm`.
# 2. Pada `class Meta`:
#    - model  : StudyLog
#    - fields : ['subject', 'topic', 'notes', 'difficulty']
# ==============================================================================

# SOLUSI LENGKAP: Definisi StudyLogForm (ModelForm)
class StudyLogForm(forms.ModelForm):
    class Meta:
        model = StudyLog
        fields = ['subject', 'topic', 'notes', 'difficulty']
