# 🔑 KUNCI JAWABAN & SOLUSI: Burhan StudyLog

---

### 1. Solusi `tracker/models.py`

```python
from django.db import models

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
```

---

### 2. Solusi `tracker/forms.py`

```python
from django import forms
from tracker.models import StudyLog

class StudyLogForm(forms.ModelForm):
    class Meta:
        model = StudyLog
        fields = ['subject', 'topic', 'notes', 'difficulty']
```

---

### 3. Solusi `tracker/views.py`

```python
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.core import serializers
from tracker.models import StudyLog
from tracker.forms import StudyLogForm

def show_logs(request):
    logs = StudyLog.objects.all().order_by('-created_at')
    form = StudyLogForm()
    context = {
        'logs': logs,
        'form': form,
    }
    return render(request, 'tracker/index.html', context)

def create_log(request):
    if request.method == 'POST':
        form = StudyLogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tracker:show_logs')
    return redirect('tracker:show_logs')

def delete_log(request, log_id):
    log = get_object_or_404(StudyLog, pk=log_id)
    log.delete()
    return redirect('tracker:show_logs')

def logs_json(request):
    data = StudyLog.objects.all()
    return HttpResponse(
        serializers.serialize('json', data),
        content_type="application/json"
    )
```

---

### 4. Solusi `tracker/tests.py` (Method `test_is_challenging_property`)

```python
    def test_is_challenging_property(self):
        self.assertFalse(self.log1.is_challenging)
        self.assertTrue(self.log2.is_challenging)
```

---

### 5. Langkah Migrasi

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 6. Menjalankan Verifikasi

```bash
python validate_quiz.py
```

*Hasil: Total Skor 100/100 dan halaman `/grade/` menampilkan Grade 100 dengan confetti.*

![Bukti Verifikasi Grade 100](assets/success.png)

