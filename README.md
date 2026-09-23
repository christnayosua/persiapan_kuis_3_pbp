# 🦉 Burhan StudyLog &middot; Persiapan Kuis 1 PBP

[![Django Version](https://img.shields.io/badge/Django-5.0+-092E20?logo=django)](https://www.djangoproject.com/)
[![Score](https://img.shields.io/badge/Auto--Grader-100%2F100-success)](#-auto-grader--bukti-kelulusan)
[![Fasilkom UI](https://img.shields.io/badge/Fasilkom-Universitas%20Indonesia-blue)](https://cs.ui.ac.id)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)

Halo teman-teman Fasilkom UI! 👋 

Menjelang **Programming Quiz 1** mata kuliah Pemrograman Berbasis Platform (CSGE602022), wajar jika merasa grogi atau bingung harus mulai latihan dari mana. Repositori **Burhan StudyLog** ini disiapkan khusus untuk kalian: sebuah simulasi kuis mandiri yang merangkum materi inti dari **Tutorial 01 hingga Tutorial 03** (fondasi Django, Model-View-Template, ModelForm, dan Data Delivery JSON).

Proyek ini sudah dilengkapi **Auto-Grader otomatis** (baik di web maupun terminal) dengan total **100 Poin**. Kalian bisa langsung menguji kode secara mandiri dan melihat perkembangan nilaimu secara instan!

---

## ⚡ Panduan Cepat Menjalankan Proyek

1. **Kloning Repositori**:
   ```bash
   git clone https://github.com/christnayosua/persiapan_kuis_1_pbp.git
   cd persiapan_kuis_1_pbp
   ```

2. **Siapkan Virtual Environment**:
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

3. **Pasang Dependensi**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan Migrasi Awal**:
   ```bash
   python manage.py migrate
   ```

5. **Nyalakan Server Pengembang**:
   ```bash
   python manage.py runserver
   ```
   Buka peramban di [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

6. **Periksa Nilai Kuis (Auto-Grader)**:
   - **Antarmuka Web**: [http://127.0.0.1:8000/grade/](http://127.0.0.1:8000/grade/)
   - **Lewat Terminal**:
     ```bash
     python validate_quiz.py
     ```

---

## 📋 5 Tugas Utama Kuis (Total 100 Poin)

Cukup cari komentar bertanda `# TODO` pada berkas-berkas terkait untuk mulai mengerjakan:

### 1. Model & Migrasi (`tracker/models.py`) &middot; 20 Poin
Buat model `StudyLog` dengan lima atribut berikut:
- `subject` : `CharField(max_length=100)` (nama mata kuliah, misal: *PBP*, *SDA*).
- `topic` : `CharField(max_length=200)` (topik materi, misal: *Django MVT*).
- `notes` : `TextField()` (catatan refleksi belajar).
- `difficulty` : `IntegerField(default=3)` (tingkat kesulitan skala 1 s.d. 5).
- `created_at` : `DateTimeField(auto_now_add=True)` (waktu pembuatan otomatis).
- **Method `__str__`**: Mengembalikan string format `f"{self.subject} - {self.topic}"`.
- **Property `is_challenging`**: Mengembalikan boolean `True` jika `self.difficulty >= 4`, selain itu `False`.

> 💡 **Tip Asdos**: Selesai mengedit model, jangan lupa eksekusi migrasinya:
> ```bash
> python manage.py makemigrations
> python manage.py migrate
> ```

---

### 2. Form ModelForm (`tracker/forms.py`) &middot; 20 Poin
Buat kelas form `StudyLogForm` turunan dari `forms.ModelForm`:
- Hubungkan `model = StudyLog`
- Daftarkan `fields = ['subject', 'topic', 'notes', 'difficulty']`

---

### 3. Logika Views & Routing (`tracker/views.py`) &middot; 20 Poin
Lengkapi empat fungsi view utama:
- **`show_logs`**: Mengambil semua data `StudyLog.objects.all().order_by('-created_at')`, membuat form kosong `StudyLogForm()`, dan mengirimnya ke context template `tracker/index.html`.
- **`create_log`**: Memvalidasi request POST dengan `form.is_valid()`, menyimpan data via `form.save()`, lalu *redirect* kembali ke `'tracker:show_logs'`.
- **`delete_log`**: Mengambil objek berdasarkan `log_id` via `get_object_or_404`, menghapusnya, lalu *redirect* ke `'tracker:show_logs'`.
- **`logs_json`**: Mengembalikan seluruh data log dalam format JSON menggunakan `serializers.serialize('json', ...)`.

---

### 4. Template & Tampilan Dinamis (`templates/tracker/index.html`) &middot; 20 Poin
Sajikan daftar catatan secara dinamis:
- Gunakan perulangan `{% for log in logs %}` untuk menampilkan kartu catatan.
- Tampilkan badge peringatan menggunakan kondisional `{% if log.is_challenging %}`.
- Sambungkan aksi tombol hapus ke URL `{% url 'tracker:delete_log' log.id %}`.
- Tangani kondisi ketika data masih kosong melalui blok `{% empty %}`.

---

### 5. Melengkapi Unit Test (`tracker/tests.py`) &middot; 20 Poin
Buka method `test_is_challenging_property`, lalu tambahkan *assertion* pengujian:
```python
self.assertFalse(self.log1.is_challenging)
self.assertTrue(self.log2.is_challenging)
```
Jalankan test suite di terminal:
```bash
python manage.py test tracker
```

---

## 🏆 Auto-Grader & Bukti Kelulusan

Setelah semua bagian di atas selesai, jalankan validator:
```bash
python validate_quiz.py
```
Kamu akan mendapatkan nilai sempurna **100/100** dan disambut trofi emas serta efek confetti di halaman browser `/grade/`:

![Bukti Kelulusan Grade 100](assets/success.png)

---

## 🔑 Kunci Jawaban & Pembahasan Solusi

Sudah mencoba mengerjakan sendiri dan ingin mencocokkan kodinganmu? Buka menu lipatan di bawah ini:

<details>
<summary><b>👉 Klik di sini untuk melihat Solusi Kode Lengkap</b></summary>

<br>

### 1. `tracker/models.py`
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

### 2. `tracker/forms.py`
```python
from django import forms
from tracker.models import StudyLog

class StudyLogForm(forms.ModelForm):
    class Meta:
        model = StudyLog
        fields = ['subject', 'topic', 'notes', 'difficulty']
```

---

### 3. `tracker/views.py`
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

### 4. `tracker/tests.py` (`test_is_challenging_property`)
```python
    def test_is_challenging_property(self):
        self.assertFalse(self.log1.is_challenging)
        self.assertTrue(self.log2.is_challenging)
```

---

### 5. Menjalankan Uji Coba Akhir
```bash
python manage.py makemigrations
python manage.py migrate
python validate_quiz.py
```
</details>

---

*Selamat berlatih dan semoga kuis PBP kalian berjalan lancar dengan hasil maksimal! 🚀*
