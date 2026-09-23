# 🦉 Burhan StudyLog — Persiapan Kuis 1 PBP (Tutorial 01 – 03)

[![Django Version](https://img.shields.io/badge/Django-5.0+-092E20?logo=django)](https://www.djangoproject.com/)
[![Score](https://img.shields.io/badge/Auto--Grader-100%2F100-success)](#-auto-grader-result)
[![Fasilkom UI](https://img.shields.io/badge/Fasilkom-Universitas%20Indonesia-blue)](https://cs.ui.ac.id)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)

Proyek latihan mandiri dan persiapan kuis untuk mata kuliah **Pemrograman Berbasis Platform (CSGE602022)**, Fakultas Ilmu Komputer, Universitas Indonesia. Proyek ini menguji pemahaman konsep fundamental Django dari materi **Tutorial 01 hingga Tutorial 03**.

Program ini mengusung skenario **Burhan StudyLog**, yaitu aplikasi web pelacak sesi belajar kuliah Burhan (mata kuliah, materi yang dipelajari, catatan reflektif, dan tingkat kesulitan). Total bobot kuis ini adalah **100 Poin** dan dilengkapi dengan **Auto-Grader otomatis** (UI web & terminal CLI).

---

## 🚀 Panduan Menjalankan Proyek

Sebelum mulai mengerjakan kuis, siapkan *environment* lokal dan jalankan server pengembang:

1. **Clone repositori**:
   ```bash
   git clone https://github.com/christnayosua/persiapan_kuis_1_pbp.git
   cd persiapan_kuis_1_pbp
   ```

2. **Buat & Aktifkan Virtual Environment**:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv env
     .\env\Scripts\Activate.ps1
     ```
   - **macOS / Linux**:
     ```bash
     python3 -m venv env
     source env/bin/activate
     ```

3. **Install Dependensi**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan Migrasi Database Awal**:
   ```bash
   python manage.py migrate
   ```

5. **Jalankan Server Lokal**:
   ```bash
   python manage.py runserver
   ```
   Akses aplikasi di peramban: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

6. **Periksa Nilai (Auto-Grader)**:
   - **Melalui Browser**: [http://127.0.0.1:8000/grade/](http://127.0.0.1:8000/grade/)
   - **Melalui Terminal**:
     ```bash
     python validate_quiz.py
     ```

---

## 📋 Panduan Soal Kuis (5 Tugas Wajib &middot; Total 100 Poin)

Cari komentar bertanda `# TODO` pada berkas-berkas proyek untuk menyelesaikan setiap bagian:

### 1. Model & Migrasi (`tracker/models.py`) &middot; 20 Poin
Definisikan model `StudyLog` dengan ketentuan atribut/field:
- `subject` : `models.CharField(max_length=100)` — Nama mata kuliah (contoh: *PBP*, *SDA*).
- `topic` : `models.CharField(max_length=200)` — Topik bahasan (contoh: *Django MVT*).
- `notes` : `models.TextField()` — Catatan reflektif/rangkuman materi belajar.
- `difficulty` : `models.IntegerField(default=3)` — Skala tingkat kesulitan (1 s.d. 5).
- `created_at` : `models.DateTimeField(auto_now_add=True)` — Waktu otomatis pembuatan catatan.
- **Method `__str__`**: Mengembalikan representasi string format `f"{self.subject} - {self.topic}"`.
- **Property `is_challenging`**: Mengembalikan nilai boolean `True` jika `self.difficulty >= 4`, selain itu `False`.

> 💡 **Penting**: Setelah memperbarui `tracker/models.py`, jalankan perintah migrasi:
> ```bash
> python manage.py makemigrations
> python manage.py migrate
> ```

---

### 2. Form Input Data Menggunakan ModelForm (`tracker/forms.py`) &middot; 20 Poin
Buat form `StudyLogForm` menggunakan `ModelForm` bawaan Django:
- Model acuan: `StudyLog`
- Atribut yang disertakan pada form (`fields`): `['subject', 'topic', 'notes', 'difficulty']`

---

### 3. Logika Views & Routing (`tracker/views.py` & `tracker/urls.py`) &middot; 20 Poin
Lengkapi fungsi-fungsi *view* berikut pada `tracker/views.py`:
- **`show_logs(request)`**: Mengambil seluruh objek `StudyLog.objects.all()` (disarankan diurutkan dari yang terbaru `order_by('-created_at')`) dan menyiapkan instance form kosong `StudyLogForm()`, lalu meneruskannya ke template `tracker/index.html` via context `{'logs': logs, 'form': form}`.
- **`create_log(request)`**: Menangani pengiriman data metode `POST`, memvalidasi form dengan `form.is_valid()`, menyimpan ke database dengan `form.save()`, lalu me-*redirect* pengguna kembali ke rute bernama `'tracker:show_logs'`.
- **`delete_log(request, log_id)`**: Mengambil objek `StudyLog` berdasarkan `log_id` menggunakan `get_object_or_404`, menghapusnya dari database, lalu *redirect* ke `'tracker:show_logs'`.
- **`logs_json(request)`**: Mengembalikan seluruh data catatan belajar dalam format JSON (`application/json`) menggunakan `serializers.serialize('json', ...)`.

---

### 4. Template DTL & Visualisasi Dinamis (`templates/tracker/index.html`) &middot; 20 Poin
Sajikan data log belajar secara dinamis menggunakan Django Template Language:
- Gunakan perulangan `{% for log in logs %}` untuk menampilkan kartu catatan.
- Tampilkan informasi mata kuliah, topik, catatan refleksi, dan tingkat kesulitan.
- Terapkan logika kondisional `{% if log.is_challenging %}` untuk menyematkan lencana tantangan tinggi.
- Tambahkan aksi penghapusan catatan yang mengarah ke URL `{% url 'tracker:delete_log' log.id %}`.
- Sediakan blok penanganan kondisi kosong `{% empty %}` saat belum ada catatan yang terdaftar.

---

### 5. Melengkapi Unit Test (`tracker/tests.py`) &middot; 20 Poin
Buka berkas `tracker/tests.py` dan cari method pengujian `test_is_challenging_property`:
- Lengkapi *assertion* untuk memvalidasi bahwa objek dengan `difficulty < 4` bernilai `False` dan objek dengan `difficulty >= 4` bernilai `True`:
  ```python
  self.assertFalse(self.log1.is_challenging)
  self.assertTrue(self.log2.is_challenging)
  ```
- Jalankan test suite untuk memastikan seluruh pengujian lulus:
  ```bash
  python manage.py test tracker
  ```

---

## 🏆 Auto-Grader Result (Target Nilai 100/100)

Saat seluruh implementasi selesai dan diverifikasi:
```bash
python validate_quiz.py
```
Aplikasi akan memberikan nilai penuh **Grade 100 / 100** dan menyajikan trofi emas beserta efek confetti pada antarmuka web `/grade/`:

![Bukti Kelulusan Grade 100](assets/success.png)

---

## 🔑 Pembahasan & Kunci Jawaban Lengkap

Bagi yang ingin mencocokkan hasil pengerjaan atau mempelajari implementasi yang benar, silakan buka menu lipatan di bawah ini:

<details>
<summary><b>👉 Klik di sini untuk melihat Solusi Kode Lengkap (Kunci Jawaban)</b></summary>

<br>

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

### 4. Solusi `tracker/tests.py` (`test_is_challenging_property`)
```python
    def test_is_challenging_property(self):
        self.assertFalse(self.log1.is_challenging)
        self.assertTrue(self.log2.is_challenging)
```

---

### 5. Eksekusi Migrasi & Validasi Akhir
```bash
python manage.py makemigrations
python manage.py migrate
python validate_quiz.py
```
</details>

---

*Selamat belajar dan mempersiapkan kuis PBP! Semoga sukses meraih nilai maksimal! 🚀*
