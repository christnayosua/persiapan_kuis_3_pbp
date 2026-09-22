# 🦉 Programming Quiz: Burhan StudyLog (Tutorial 01 – 03)
**Pemrograman Berbasis Platform (CSGE602022) &middot; Fasilkom Universitas Indonesia**

---

### 👋 Halo semuanya!
Di praktikum kali ini, kita akan melakukan latihan *hands-on coding* singkat untuk menguji dan memperkuat pemahaman kamu dari materi **Tutorial 01 hingga Tutorial 03**. 

Program ini diberi nama **Burhan StudyLog**, yaitu sebuah web app sederhana untuk mencatat sesi belajar kuliah Burhan (mata kuliah, materi yang dipelajari, catatan reflektif, dan tingkat kesulitan).

Total nilai kuis ini adalah **100 Poin**. Proyek ini sudah dilengkapi dengan **Auto-Grader otomatis**—setiap kali kamu menyelesaikan suatu bagian, kamu bisa langsung melihat poinmu bertambah di terminal atau di browser!

---

## 🎯 Petunjuk Menjalankan Proyek

Sebelum mulai mengerjakan kuis, pastikan server lokal dan environment kamu sudah siap:

1. **Buka terminal** dan masuk ke direktori kuis ini:
   ```bash
   cd kuis_pbp_1_3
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
3. **Jalankan Migrasi Awal**:
   ```bash
   python manage.py migrate
   ```
4. **Jalankan Server Lokal**:
   ```bash
   python manage.py runserver
   ```
   Aplikasi dapat dibuka di browser pada: `http://127.0.0.1:8000/`

5. **Cara Cek Nilai (Auto-Grader)**:
   - Lewat Browser: Buka `http://127.0.0.1:8000/grade/`
   - Lewat Terminal: Jalankan `python validate_quiz.py`

---

## 📋 Daftar Tugas yang Wajib Dikerjakan

Cari tanda komentar `# TODO` pada berkas-berkas proyek:

### 1. Model & Migrasi (`tracker/models.py`) &middot; 20 Poin
Definisikan model `StudyLog` dengan ketentuan field:
- `subject` : `models.CharField(max_length=100)`
- `topic` : `models.CharField(max_length=200)`
- `notes` : `models.TextField()`
- `difficulty` : `models.IntegerField(default=3)`
- `created_at` : `models.DateTimeField(auto_now_add=True)`
- **Method `__str__`**: Mengembalikan string `f"{self.subject} - {self.topic}"`
- **Property `is_challenging`**: Mengembalikan `True` jika `self.difficulty >= 4`, selain itu `False`.

> 💡 **Jangan Lupa**: Setelah mengubah `models.py`, jalankan perintah migrasi:
> ```bash
> python manage.py makemigrations
> python manage.py migrate
> ```

---

### 2. Form Input Data (`tracker/forms.py`) &middot; 20 Poin
Buat form `StudyLogForm` menggunakan `ModelForm` bawaan Django:
- Model: `StudyLog`
- Fields: `['subject', 'topic', 'notes', 'difficulty']`

---

### 3. Logika Views & Routing (`tracker/views.py` & `tracker/urls.py`) &middot; 20 Poin
Lengkapi fungsi-fungsi view di `tracker/views.py`:
- `show_logs(request)`: Mengambil seluruh objek `StudyLog.objects.all()` dan menyiapkan `StudyLogForm()`, lalu mengirimnya ke template `tracker/index.html` via context `{'logs': logs, 'form': form}`.
- `create_log(request)`: Menerima request POST, memvalidasi form dengan `form.is_valid()`, menyimpan data dengan `form.save()`, lalu redirect ke `'tracker:show_logs'`.
- `delete_log(request, log_id)`: Mengambil objek sesuai `log_id`, menghapusnya dari database, lalu redirect ke `'tracker:show_logs'`.
- `logs_json(request)`: Mengembalikan seluruh data `StudyLog` dalam format JSON (`application/json`).

Pastikan rute URL di `tracker/urls.py` sudah terdaftar dengan benar.

---

### 4. Template DTL & Visualisasi (`templates/tracker/index.html`) &middot; 20 Poin
Tampilkan data log belajar secara dinamis:
- Gunakan perulangan `{% for log in logs %}` untuk menampilkan setiap kartu catatan.
- Tampilkan mata kuliah, topik, catatan, dan tingkat kesulitan.
- Gunakan kondisional `{% if log.is_challenging %}` untuk menampilkan lencana tantangan tinggi.
- Tambahkan tautan hapus: `{% url 'tracker:delete_log' log.id %}`.
- Berikan pesan kosong menggunakan blok `{% empty %}` jika belum ada catatan yang tersimpan.

---

### 5. Melengkapi Unit Test (`tracker/tests.py`) &middot; 20 Poin
Buka `tracker/tests.py`, cari method `test_is_challenging_property`:
- Lengkapi assertions untuk menguji bahwa objek dengan difficulty < 4 bernilai `False` dan difficulty >= 4 bernilai `True`:
  ```python
  self.assertFalse(self.log1.is_challenging)
  self.assertTrue(self.log2.is_challenging)
  ```
- Jalankan test untuk memastikannya lulus:
  ```bash
  python manage.py test tracker
  ```

---

## 🏆 Kriteria Lulus: UI Grade 100!

Jika seluruh 5 komponen di atas selesai kamu kerjakan:
1. Jalankan `python validate_quiz.py` di terminal.
2. Buka halaman `http://127.0.0.1:8000/grade/` di browser.
3. Kamu akan disambut dengan **Trofi Emas, Hujan Confetti Animasi, dan Nilai Sempurna: GRADE 100 / 100! 🎉**

![Bukti Kelulusan Grade 100](assets/success.png)

*Selamat mengerjakan kuis, nikmati proses belajarnya, dan semoga sukses!* 
