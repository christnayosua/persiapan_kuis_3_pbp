from django import forms
from tracker.models import StudyLog

# ==============================================================================
# TUGAS 2 (Bagian A): Form Input Data Menggunakan ModelForm
# ==============================================================================
# ModelForm mempermudah pembuatan form HTML yang terikat langsung ke model Django.
#
# Spesifikasi:
# 1. Buat kelas form bernama `StudyLogForm` turunan dari `forms.ModelForm`.
# 2. Pada `class Meta`:
#    - model  : StudyLog
#    - fields : ['subject', 'topic', 'notes', 'reference_url', 'difficulty']
# ==============================================================================

class StudyLogForm(forms.ModelForm):
    class Meta:
        model = StudyLog
        fields = ['subject', 'topic', 'notes', 'reference_url', 'difficulty']
        widgets = {
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Misal: PBP, SDA, Basdat',
                'required': True
            }),
            'topic': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Misal: Implementasi ModelForm & JSON Delivery',
                'required': True
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tuliskan hal penting yang kamu pahami atau tantangan yang dihadapi...',
                'required': True
            }),
            'reference_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://docs.djangoproject.com/ (opsional)'
            }),
            'difficulty': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 5,
                'required': True
            }),
        }
