# 🦉 Burhan StudyLog — Persiapan Kuis 1 PBP (Tutorial 01 – 03)

[![Django Version](https://img.shields.io/badge/Django-5.0+-092E20?logo=django)](https://www.djangoproject.com/)
[![Score](https://img.shields.io/badge/Auto--Grader-100%2F100-success)](#-auto-grader-result)
[![Fasilkom UI](https://img.shields.io/badge/Fasilkom-Universitas%20Indonesia-blue)](https://cs.ui.ac.id)

Proyek latihan mandiri dan persiapan kuis untuk mata kuliah **Pemrograman Berbasis Platform (CSGE602022)**, Fakultas Ilmu Komputer, Universitas Indonesia. Proyek ini menguji pemahaman konsep fundamental Django dari materi **Tutorial 01 hingga Tutorial 03**.

---

## 🏆 Auto-Grader Result

Semua kriteria tugas (Model & Migration, ModelForm, Views & Routing, DTL Template, Unit Testing) berhasil diuji secara otomatis dan memperoleh nilai sempurna:

![Bukti Kelulusan Grade 100](assets/success.png)

---

## 📁 Struktur Direktori & Komponen

- `SOAL_KUIS.md` : Panduan lengkap soal kuis dan instruksi pengerjaan per bagian.
- `KUNCI_JAWABAN.md` : Referensi solusi lengkap dan pembahasan implementasi.
- `STARTER_PACK/` : Berkas awal bertanda `# TODO` untuk latihan mandiri dari awal.
- `tracker/` : Aplikasi Django utama (Models, Forms, Views, Tests, Urls).
- `studylog_project/` : Konfigurasi proyek Django (Settings, Root URLs).
- `templates/` : Template antarmuka web berbasis Django Template Language (DTL).
- `static/` : Berkas aset statis CSS dan styling kustom.
- `validate_quiz.py` : Script validasi otomatis berbasis terminal.

---

## 🚀 Cara Menjalankan Proyek

1. **Clone repositori**:
   ```bash
   git clone https://github.com/christnayosua/persiapan_kuis_1_pbp.git
   cd persiapan_kuis_1_pbp
   ```

2. **Aktifkan Virtual Environment**:
   - Windows:
     ```powershell
     ..\env\Scripts\activate
     ```
   - macOS / Linux:
     ```bash
     source ../env/bin/activate
     ```

3. **Install Dependensi**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan Migrasi Database**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Jalankan Development Server**:
   ```bash
   python manage.py runserver
   ```
   Buka `http://127.0.0.1:8000/` di browser.

6. **Cek Nilai & Auto-Grader**:
   - Browser: `http://127.0.0.1:8000/grade/`
   - Terminal: `python validate_quiz.py`
