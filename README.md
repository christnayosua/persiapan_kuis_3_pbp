# Pacil Event Hub — Latihan Kuis Programming 3 PBP

Latihan simulasi **Programming Quiz 3**. Latihan ini dirancang mengikuti cakupan BRP Kuis 3 dan rangkaian **Tutorial 07–10 / Individual Assignment 6–9**:

1. **Django REST Framework (`backend/`)**: proyek API siap pakai yang tinggal dijalankan (`migrate`, `seed_data`, `runserver`), lengkap dengan `TokenAuthentication`, endpoint login/logout token, konfigurasi CORS, sanitasi input, dan unit test `APITestCase`.
2. **Flutter (`mobile/`)**: aplikasi mobile lintas platform (*Basic Widgets*, *Navigation & Drawer*, *Forms & Validation*, *JSON Serialization* dengan `json_serializable`, *Backend Integration* dengan `FutureBuilder` + `RefreshIndicator`, `MultiProvider`, route guard `ensureLoggedIn`, serta penanganan status `401`).

Pada branch `main`, bagian `backend/` sudah berfungsi penuh sedangkan kode Flutter di `mobile/` disediakan dalam bentuk *starter template* bertanda `// TODO` (skor awal `0/100`). Seluruh implementasi dapat diuji secara bertahap menggunakan skrip `validate_quiz.py`.

---

## Struktur Proyek & Kontrak API DRF

```text
prep_quiz_3/
├── backend/                  # Proyek Django REST Framework (siap dijalankan)
│   ├── config/               # settings.py (CORS + TokenAuth) & urls.py
│   ├── events/               # Model CampusEvent, serializer, permissions, views, seed_data
│   ├── manage.py
│   └── requirements.txt
├── mobile/                   # Aplikasi Flutter (target pengerjaan kuis)
│   ├── lib/
│   │   ├── config/           # api_config.dart (penentuan baseUrl lintas platform)
│   │   ├── models/           # Tugas 4: campus_event.dart (+ hasil build_runner *.g.dart)
│   │   ├── services/         # Tugas 4: api_client.dart & auth_state.dart
│   │   ├── widgets/          # Tugas 1 & 2: info_card.dart, item_card.dart, left_drawer.dart, auth_guard.dart
│   │   ├── screens/          # Tugas 1-5: home, event_list, event_detail, event_form, login
│   │   └── main.dart         # MultiProvider (ApiClient + AuthState)
│   ├── test/
│   │   ├── grader/           # Test suite otomatis per tugas (jangan diubah)
│   │   └── student_test.dart # Tugas 5: pengujian mandiri mahasiswa
│   ├── analysis_options.yaml # Pengecualian linter untuk **/*.g.dart
│   └── pubspec.yaml
├── validate_quiz.py          # Auto-grader 100 poin + konversi rubrik 0.0 - 4.0
└── README.md
```

### Daftar Endpoint Backend (`/api/v1/`)

| Endpoint | Method | Autentikasi | Fungsi |
|---|---|---|---|
| `/api/v1/events/` | `GET` | Publik | Daftar acara; mendukung query `?search=` dan `?category=` |
| `/api/v1/events/` | `POST` | `Authorization: Token <key>` | Membuat acara baru (pemilik diset dari user token) |
| `/api/v1/events/<uuid:event_id>/` | `GET` | Publik | Detail satu acara |
| `/api/v1/events/<uuid:event_id>/` | `PUT`, `PATCH`, `DELETE` | Owner / Staff | Memperbarui atau menghapus acara milik sendiri |
| `/api/v1/events/<uuid:event_id>/rsvp/` | `POST` | `Authorization: Token <key>` | Toggle status RSVP pengguna aktif pada acara |
| `/api/v1/auth/token/` | `POST` | Publik | Menukar `username` & `password` dengan DRF Token |
| `/api/v1/auth/logout/` | `POST` | `Authorization: Token <key>` | Mencabut token sesi aktif (`204 No Content`) |
| `/api/v1/auth/register/` | `POST` | Publik | Mendaftarkan akun baru sekaligus menerbitkan Token |
| `/api/v1/auth/me/` | `GET` | `Authorization: Token <key>` | Memeriksa identitas akun pemegang token |

### Akun Demo Lokal (`seed_data`)

- username `burhan`, password `pbp2026!`

---

## Panduan Setup & Menjalankan Proyek

### 1. Menjalankan Backend DRF

Buka terminal di direktori `backend/`:

- **Windows (PowerShell)**:
  ```powershell
  cd backend
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  python manage.py migrate
  python manage.py seed_data
  python manage.py runserver
  ```
- **macOS / Linux**:
  ```bash
  cd backend
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
  python manage.py migrate
  python manage.py seed_data
  python manage.py runserver
  ```

Jika ingin memverifikasi backend terlebih dahulu, jalankan `python manage.py test events`.

### 2. Menjalankan Aplikasi Flutter

Buka terminal kedua di direktori `mobile/`:

```bash
cd mobile
flutter pub get
```

Setelah melengkapi model `@JsonSerializable` pada Tugas 4, jalankan generator kode:

```bash
dart run build_runner build
```

> **Catatan**: Berkas hasil generasi `*.g.dart` dikecualikan di `.gitignore` dan `analysis_options.yaml` (`exclude: ["**/*.g.dart"]`). Pada `build_runner >= 2.15`, flag `--delete-conflicting-outputs` sudah dihapus dan akan diabaikan; tambahkan flag tersebut hanya jika kamu memakai versi yang lebih lama.

Menjalankan aplikasi:

- **Chrome (Web) atau Desktop (Windows/macOS)**:
  ```bash
  flutter run -d chrome
  ```
- **Android Emulator**:
  ```bash
  flutter run
  ```

Berkas `lib/config/api_config.dart` sudah otomatis mengarahkan Android Emulator ke `http://10.0.2.2:8000` (alamat loopback host dari dalam emulator Android) dan Web/Desktop ke `http://127.0.0.1:8000`. Jika menjalankan di perangkat fisik dalam satu jaringan Wi-Fi, jalankan server Django pada `0.0.0.0:8000` lalu override alamat API saat build/run:

```bash
flutter run --dart-define=API_BASE_URL=http://192.168.1.10:8000
```

### 3. Menjalankan Auto-Grader & Pemeriksaan Statis

Dari root repositori (`prep_quiz_3/`):

```bash
python validate_quiz.py
```

Untuk sekaligus mengecek kesiapan backend DRF (`manage.py check` dan `manage.py test events`):

```bash
python validate_quiz.py --check-backend
```

Sebelum mengumpulkan atau membandingkan hasil akhir, pastikan kode Flutter lolos pemeriksaan statis dan format:

```bash
cd mobile
dart format --output=none --set-exit-if-changed lib test
flutter analyze
```

---

## Deskripsi Soal: 5 Tugas Utama Kuis (Total 100 Poin)

Cari penanda `// TODO` pada berkas-berkas di dalam `mobile/` dan lengkapi sesuai kontrak berikut. Jangan mengubah nama kelas, parameter konstruktor wajib, maupun `Key` widget agar pengujian grader tetap berjalan.

### Tugas 1 — Basic Flutter Widgets (`20 Poin`)

Target berkas: `lib/widgets/info_card.dart`, `lib/widgets/item_card.dart`, `lib/screens/home_screen.dart`

1. **`InfoCard` (`StatelessWidget`)**:
   - Menerima `title` dan `content`.
   - Menampilkan keduanya di dalam `Card` yang rapi dan tidak menyebabkan overflow pada layar sempit.
2. **`ItemHomepage` & `ItemCard` (`StatelessWidget`)**:
   - `ItemHomepage` menyimpan `name`, `icon`, `color`, dan callback opsional `onTap`.
   - Saat `ItemCard` diketuk (`InkWell.onTap`), tampilkan `SnackBar` bertuliskan `Kamu telah menekan tombol <item.name>!` (bersihkan snackbar sebelumnya via `hideCurrentSnackBar()`), lalu panggil `item.onTap?.call()`.
3. **`HomeScreen` (`StatelessWidget`)**:
   - Menampilkan `AppBar` berjudul `'Pacil Event Hub'` dan `drawer: const LeftDrawer()`.
   - Menggunakan `SafeArea` dan `SingleChildScrollView`.
   - Menampilkan tepat 3 `InfoCard` (`'Nama'`, `'NPM'`, `'Kelas'`) dan 3 `ItemCard` dalam `GridView.count(crossAxisCount: 3, ...)`:
     - `'Daftar Acara'` (navigasi ke `EventListScreen`)
     - `'Tambah Acara'` (dilindungi route guard `ensureLoggedIn(context)` sebelum membuka `EventFormScreen`)
     - `'Masuk'` (navigasi ke `LoginScreen`) atau `'Keluar'` (memanggil `auth.logout()` saat `auth.isLoggedIn` bernilai `true`).

> **Catatan**: Halaman beranda tidak menyimpan state lokal yang berubah sendiri; status login diambil dari `AuthState` lewat `context.watch<AuthState>()`. Oleh karena itu `HomeScreen` cukup dibuat sebagai `StatelessWidget` agar widget tree lebih ringan dan mudah diuji.

---

### Tugas 2 — Navigation, Drawer, Route Guard, & Detail Screen (`20 Poin`)

Target berkas: `lib/widgets/left_drawer.dart`, `lib/widgets/auth_guard.dart`, `lib/screens/event_detail_screen.dart`

1. **`ensureLoggedIn(BuildContext context)` (`lib/widgets/auth_guard.dart`)**:
   - Mengembalikan `true` langsung jika `context.read<AuthState>().isLoggedIn` sudah bernilai `true`.
   - Jika belum login, mendorong `LoginScreen` via `Navigator.push<bool>(...)` dan mengembalikan status login setelah kembali (`context.mounted`).
2. **`LeftDrawer` (`StatelessWidget`)**:
   - Menampilkan `DrawerHeader` berisi judul `'Pacil Event Hub'` dan status akun (`'Akun aktif: <username>'` jika login, atau `'Mode Tamu (Belum Masuk)'` jika belum login).
   - Menyediakan `ListTile` navigasi:
     - `'Beranda'` (`Navigator.pushReplacement` ke `HomeScreen`)
     - `'Daftar Acara'` (`Navigator.pushReplacement` ke `EventListScreen`)
     - `'Tambah Acara'` (menutup drawer, memanggil `ensureLoggedIn`, lalu `Navigator.push` ke `EventFormScreen`)
     - `'Masuk'` atau `'Keluar'` (memanggil `await context.read<AuthState>().logout()`) sesuai status `AuthState`.
3. **`EventDetailScreen` (`StatefulWidget`)**:
   - Menampilkan `AppBar` berjudul `'Detail Acara'`.
   - Merender `event.title`, `event.categoryLabel`, `event.organizer`, `event.eventDate`, `event.location`, jumlah peserta dalam format `'$_rsvpCount / ${event.capacity} peserta'`, dan `event.description`.
   - Menampilkan chip `'Unggulan'` hanya ketika `event.isFeatured == true`.
   - Menampilkan baris `'Tautan Registrasi'` berisi `event.registrationUrl` hanya ketika nilainya tidak null dan tidak kosong.

---

### Tugas 3 — Forms, Input Validation, & Submission Dialog (`20 Poin`)

Target berkas: `lib/screens/event_form_screen.dart`

1. Bungkus seluruh input dalam widget `Form` menggunakan `GlobalKey<FormState>` dan pasang `drawer: const LeftDrawer()` pada `Scaffold`.
2. Sediakan field dengan `Key` dan aturan validasi berikut:
   - `Key('field_title')` (`TextFormField`): wajib diisi (`'Judul acara wajib diisi.'`), minimal 3 karakter (`'Judul acara minimal 3 karakter.'`).
   - `Key('field_organizer')` (`TextFormField`): wajib diisi (`'Penyelenggara wajib diisi.'`).
   - `Key('field_category')` (`DropdownButtonFormField<String>`): opsi `'workshop'`, `'seminar'`, `'asistensi'`, `'kompetisi'`.
   - `Key('field_location')` (`TextFormField`): wajib diisi (`'Lokasi acara wajib diisi.'`).
   - `Key('field_event_date')` (`TextFormField` + tombol `showDatePicker`): wajib diisi (`'Tanggal acara wajib diisi.'`), format `YYYY-MM-DD`, dan valid sebagai tanggal kalender nyata (`'Tanggal kalender tidak valid.'`).
   - `Key('field_capacity')` (`TextFormField`): wajib berupa bilangan bulat `> 0` (`'Kapasitas harus berupa angka lebih dari 0.'`).
   - `Key('field_description')` (`TextFormField`): wajib diisi (`'Deskripsi acara wajib diisi.'`), minimal 10 karakter (`'Deskripsi acara minimal 10 karakter.'`).
   - `Key('field_registration_url')` (`TextFormField`): opsional; jika diisi harus URL `http://` atau `https://` yang valid (`'Tautan registrasi harus diawali http:// atau https://.'`).
   - `Key('field_is_featured')` (`SwitchListTile`): menandai acara unggulan.
   - `Key('submit_event_button')` (`ElevatedButton`): tombol `'Simpan Acara'`.
3. Alur submit saat validasi lolos:
   - Jika `!auth.isLoggedIn`, tampilkan `SnackBar` peringatan dan panggil `ensureLoggedIn(context)` tanpa mengirim `POST` ke API.
   - Jika sudah login, buat objek `CampusEvent` bertipe (tanpa `id`) dan kirim melalui `context.read<ApiClient>().createEvent(newEvent, token: auth.token!)`.
   - Jika server mengembalikan `ApiException` berstatus `401`, hapus sesi via `await auth.logout()`, tampilkan `SnackBar` `'Sesi telah berakhir. Silakan masuk kembali.'`, lalu panggil `await ensureLoggedIn(context)`.
   - Setelah sukses (`201 Created`), matikan loading indicator lalu tampilkan `AlertDialog` berjudul `'Acara Berhasil Dibuat'` yang merangkum data acara beserta tombol `'Tutup'`.

> **Catatan**: Jangan membiarkan `DateTime.tryParse('2026-02-31')` lolos begitu saja karena parser standar Dart menggesernya ke bulan Maret. Verifikasi ulang `parsed.year == year && parsed.month == month && parsed.day == day`. Selain itu, selalu cek `Navigator.canPop(context)` sebelum memanggil `Navigator.pop` agar screen tetap aman ketika dibuka sebagai root widget pada test.

---

### Tugas 4 — Model `json_serializable`, `ApiClient`, & Token Authentication (`20 Poin`)

Target berkas: `lib/models/campus_event.dart`, `lib/services/api_client.dart`, `lib/services/auth_state.dart`, `lib/screens/login_screen.dart`

1. **`CampusEvent`**:
   - Anotasikan dengan `@JsonSerializable(fieldRename: FieldRename.snake)` dan daftarkan `part 'campus_event.g.dart';`.
   - Jadikan `id` bertipe `String?` dengan anotasi `@JsonKey(includeToJson: false)`. Tandai pula field read-only milik server (`ownerUsername`, `rsvpCount`, `isRsvped`, `createdAt`) dengan `includeToJson: false` agar `toJson()` tidak mengirim field read-only saat `POST`.
   - Implementasikan `factory CampusEvent.fromJson(...)`, `Map<String, dynamic> toJson()`, serta getter `categoryLabel`.
   - Jalankan `dart run build_runner build` untuk menghasilkan `lib/models/campus_event.g.dart`.
2. **`ApiClient`**:
   - `fetchEvents({String? search, String? category, String? token})`: `GET /api/v1/events/` dengan query parameter opsional `search` dan `category` (abaikan jika `'all'`), serta header `Authorization: Token <token>` bila tersedia.
   - `createEvent(CampusEvent event, {required String token})`: `POST /api/v1/events/` mengirim `jsonEncode(event.toJson())` dengan `Content-Type: application/json; charset=UTF-8` dan `Authorization: Token <token>`.
   - `toggleRsvp(String eventId, {required String token})`: `POST /api/v1/events/$eventId/rsvp/` mengembalikan `RsvpResult`.
   - `obtainToken({required String username, required String password})`: `POST /api/v1/auth/token/` mengembalikan `AuthTokenResult`, atau melempar `ApiException` jika gagal.
   - `logout({required String token})`: `POST /api/v1/auth/logout/` dengan `Authorization: Token <token>` untuk mencabut token (`204 No Content`).
3. **`AuthState` (`ChangeNotifier`)**:
   - Menerima `ApiClient` melalui konstruktor `AuthState(this._apiClient, {String? initialToken, String? initialUsername})` (disediakan lewat `MultiProvider` pada `main.dart`).
   - `login(...)` memanggil `_apiClient.obtainToken(...)`, menyimpan `_token` dan `_username`, lalu memanggil `notifyListeners()`.
   - `logout()` memanggil `_apiClient.logout(token: currentToken)` di dalam blok `try / on ApiException / finally` agar sesi lokal tetap dibersihkan meskipun token sudah dicabut di server.
4. **`LoginScreen`**:
   - Form dengan `Key('login_username')`, `Key('login_password')`, dan `Key('login_submit_button')`.
   - Memvalidasi input tidak kosong, memanggil `context.read<AuthState>().login(...)`, menampilkan `SnackBar` pesan error bila `ApiException` terjadi, dan menutup halaman jika berhasil.

---

### Tugas 5 — `FutureBuilder`, Search/Filter, RSVP, & Unit/Widget Test (`20 Poin`)

Target berkas: `lib/screens/event_list_screen.dart` + `lib/screens/event_detail_screen.dart` (`15 Poin`), `test/student_test.dart` (`5 Poin`)

1. **`EventListScreen`**:
   - Inisialisasi `Future<List<CampusEvent>> _eventsFuture` di `initState()` (bukan di dalam `build()`) menggunakan `context.read<ApiClient>()`.
   - Tangani seluruh state `FutureBuilder`:
     - Loading (`ConnectionState.waiting`): tampilkan `CircularProgressIndicator`.
     - Error (`snapshot.hasError`): tampilkan pesan error dan tombol `Key('retry_button')` bertuliskan `'Coba Lagi'` untuk memuat ulang.
     - Kosong (`events.isEmpty`): bungkus dalam `RefreshIndicator` dan tampilkan teks `'Belum ada acara yang ditemukan.'`.
     - Terisi: bungkus `ListView.builder` dalam `RefreshIndicator`; mengetuk kartu membuka `EventDetailScreen` dan menyegarkan daftar saat kembali.
   - Sediakan `TextField(key: const Key('search_events_field'))` dan chip kategori untuk memicu pemuatan ulang ke API, serta `FloatingActionButton(key: const Key('fab_add_event'))` yang dilindungi `ensureLoggedIn(context)` menuju `EventFormScreen`.
2. **Tombol RSVP di `EventDetailScreen`**:
   - `ElevatedButton.icon(key: const Key('rsvp_button'))` menampilkan `'Daftar RSVP'` atau `'Batalkan RSVP'`.
   - Jika tamu belum login menekan tombol, tampilkan `SnackBar` dan panggil `ensureLoggedIn(context)`.
   - Jika sudah login, panggil `context.read<ApiClient>().toggleRsvp(...)`, tangani `401` dengan membersihkan sesi + `ensureLoggedIn(context)`, serta perbarui `_isRsvped` dan `_rsvpCount` dengan pengecekan `if (!mounted) return;`.
3. **Pengujian Mandiri (`test/student_test.dart`)**:
   - Tulis minimal 2 test bermakna: pengujian unit `CampusEvent.fromJson` (termasuk field opsional bernilai `null`) dan pengujian widget validasi `EventFormScreen`.

> **Catatan**: Memanggil fetch HTTP langsung di dalam `build()` membuat `FutureBuilder` terus mengulang request setiap kali keyboard muncul atau `setState` terpanggil. Selalu simpan `Future` di variabel state yang diinisialisasi pada `initState()` dan hanya diganti saat pengguna melakukan refresh, pencarian, atau filter.

---

## Rubrik Penilaian (Skala 0.0 – 4.0 & Pemetaan 100 Poin)

Penilaian mengikuti standar rubrik mata kuliah PBP Fasilkom UI (skala `0.0` hingga `4.0`) yang dipetakan dari hasil auto-grader `validate_quiz.py`:

| Skor Auto-Grader | Skala PBP | Kategori | Deskripsi Kriteria (Konteks Flutter & DRF) |
|---|---|---|---|
| `100` *(+ inisiatif)* | **4.0** | **Exceeds Expectation** | Seluruh spesifikasi diimplementasikan sempurna, lolos `dart format --output=none --set-exit-if-changed lib test` dan `flutter analyze` tanpa isu, plus menunjukkan inisiatif rekayasa perangkat lunak bernilai tambah: pengujian mandiri menyeluruh dengan skenario negatif/edge case (`test/student_test.dart`), validasi input defensif (mis. validasi kalender riil & URL), penanganan `401` dan `mounted` yang aman, serta UI/UX rapi. *Pemberian nilai 4.0 bergantung pada tinjauan penilai.* |
| `85 – 100` | **3.5** | **Expected** | Memenuhi seluruh kriteria dan instruksi secara akurat tanpa bug berarti. Seluruh widget dasar, navigasi, route guard, form, serialisasi `json_serializable`, integrasi API `GET`/`POST`, autentikasi token + logout, serta unit/widget test berjalan dengan baik. |
| `70 – 84` | **3.0** | **Good** | Memenuhi standar fungsional utama, namun masih terdapat bug minor, penanganan edge case (seperti empty/error/retry state atau validasi lanjutan) yang belum lengkap, atau struktur kode yang kurang rapi. |
| `45 – 69` | **2.0** | **Fair** | Terimplementasi sebagian. Beberapa fitur mengalami error saat navigasi, validasi form bermasalah, atau terjadi ketidaksesuaian parsing JSON dan manajemen state autentikasi. |
| `1 – 44` | **1.0** | **Poor** | Pekerjaan tidak lengkap. Aplikasi gagal berjalan atau gagal mengimplementasikan mayoritas komponen kuis. |
| `0` | **0.0** | **Failed** | Tidak dikerjakan atau tidak bisa dijalankan sama sekali. |

---

## Kunci Jawaban & Pembahasan Solusi

Setelah mencoba mengerjakan sendiri dan memverifikasi dengan `python validate_quiz.py`, kamu dapat mencocokkan kode dengan pembahasan di bawah ini atau membandingkannya langsung lewat branch `solution`:

```bash
git diff main..solution
```

<details>
<summary><b>Klik untuk membuka kunci jawaban lengkap (selaras dengan branch solution)</b></summary>

### 1. `mobile/lib/widgets/info_card.dart`

```dart
import 'package:flutter/material.dart';

class InfoCard extends StatelessWidget {
  final String title;
  final String content;

  const InfoCard({super.key, required this.title, required this.content});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Card(
      elevation: 1.5,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      child: Padding(
        padding: const EdgeInsets.symmetric(vertical: 12, horizontal: 8),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text(
              title,
              style: theme.textTheme.labelMedium?.copyWith(
                fontWeight: FontWeight.w700,
                color: theme.colorScheme.primary,
              ),
              textAlign: TextAlign.center,
            ),
            const SizedBox(height: 6),
            Text(
              content,
              style: theme.textTheme.bodySmall?.copyWith(
                fontWeight: FontWeight.w500,
              ),
              textAlign: TextAlign.center,
              maxLines: 2,
              overflow: TextOverflow.ellipsis,
            ),
          ],
        ),
      ),
    );
  }
}
```

### 2. `mobile/lib/widgets/item_card.dart`

```dart
import 'package:flutter/material.dart';

class ItemHomepage {
  final String name;
  final IconData icon;
  final Color color;
  final VoidCallback? onTap;

  const ItemHomepage({
    required this.name,
    required this.icon,
    required this.color,
    this.onTap,
  });
}

class ItemCard extends StatelessWidget {
  final ItemHomepage item;

  const ItemCard({super.key, required this.item});

  @override
  Widget build(BuildContext context) {
    return Material(
      color: item.color,
      borderRadius: BorderRadius.circular(14),
      elevation: 2,
      child: InkWell(
        borderRadius: BorderRadius.circular(14),
        onTap: () {
          ScaffoldMessenger.of(context)
            ..hideCurrentSnackBar()
            ..showSnackBar(
              SnackBar(
                content: Text('Kamu telah menekan tombol ${item.name}!'),
              ),
            );
          item.onTap?.call();
        },
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 12),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(item.icon, color: Colors.white, size: 30),
              const SizedBox(height: 8),
              Text(
                item.name,
                textAlign: TextAlign.center,
                maxLines: 2,
                overflow: TextOverflow.ellipsis,
                style: const TextStyle(
                  color: Colors.white,
                  fontWeight: FontWeight.w600,
                  fontSize: 13,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
```

### 3. `mobile/lib/widgets/auth_guard.dart`

```dart
import 'package:flutter/material.dart';
import 'package:pacil_event_hub/screens/login_screen.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

/// Memastikan pengguna terautentikasi sebelum membuka halaman atau aksi tulis.
/// Mengarahkan pengguna ke [LoginScreen] apabila belum masuk.
Future<bool> ensureLoggedIn(BuildContext context) async {
  final auth = context.read<AuthState>();
  if (auth.isLoggedIn) {
    return true;
  }

  final loggedIn = await Navigator.push<bool>(
    context,
    MaterialPageRoute(builder: (_) => const LoginScreen()),
  );
  if (!context.mounted) {
    return false;
  }
  return (loggedIn ?? false) && context.read<AuthState>().isLoggedIn;
}
```

### 4. `mobile/lib/widgets/left_drawer.dart`

```dart
import 'package:flutter/material.dart';
import 'package:pacil_event_hub/screens/event_form_screen.dart';
import 'package:pacil_event_hub/screens/event_list_screen.dart';
import 'package:pacil_event_hub/screens/home_screen.dart';
import 'package:pacil_event_hub/screens/login_screen.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:pacil_event_hub/widgets/auth_guard.dart';
import 'package:provider/provider.dart';

class LeftDrawer extends StatelessWidget {
  const LeftDrawer({super.key});

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthState>();
    final theme = Theme.of(context);

    return Drawer(
      child: ListView(
        padding: EdgeInsets.zero,
        children: [
          DrawerHeader(
            decoration: BoxDecoration(color: theme.colorScheme.primary),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              mainAxisAlignment: MainAxisAlignment.end,
              children: [
                const Text(
                  'Pacil Event Hub',
                  style: TextStyle(
                    color: Colors.white,
                    fontSize: 22,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                const SizedBox(height: 6),
                Text(
                  auth.isLoggedIn
                      ? 'Akun aktif: ${auth.username}'
                      : 'Mode Tamu (Belum Masuk)',
                  style: const TextStyle(color: Colors.white70, fontSize: 13),
                ),
              ],
            ),
          ),
          ListTile(
            leading: const Icon(Icons.home_outlined),
            title: const Text('Beranda'),
            onTap: () {
              Navigator.pop(context);
              Navigator.pushReplacement(
                context,
                MaterialPageRoute(builder: (_) => const HomeScreen()),
              );
            },
          ),
          ListTile(
            leading: const Icon(Icons.event_note_outlined),
            title: const Text('Daftar Acara'),
            onTap: () {
              Navigator.pop(context);
              Navigator.pushReplacement(
                context,
                MaterialPageRoute(builder: (_) => const EventListScreen()),
              );
            },
          ),
          ListTile(
            leading: const Icon(Icons.add_circle_outline),
            title: const Text('Tambah Acara'),
            onTap: () async {
              final navigator = Navigator.of(context);
              navigator.pop();
              final canProceed = await ensureLoggedIn(navigator.context);
              if (!canProceed || !navigator.mounted) {
                return;
              }
              await navigator.push(
                MaterialPageRoute(builder: (_) => const EventFormScreen()),
              );
            },
          ),
          const Divider(),
          if (auth.isLoggedIn)
            ListTile(
              leading: const Icon(Icons.logout),
              title: const Text('Keluar'),
              onTap: () async {
                final navigator = Navigator.of(context);
                final messenger = ScaffoldMessenger.of(context);
                await context.read<AuthState>().logout();
                if (navigator.mounted) {
                  navigator.pop();
                }
                messenger
                  ..hideCurrentSnackBar()
                  ..showSnackBar(
                    const SnackBar(content: Text('Berhasil keluar dari akun.')),
                  );
              },
            )
          else
            ListTile(
              leading: const Icon(Icons.login),
              title: const Text('Masuk'),
              onTap: () {
                Navigator.pop(context);
                Navigator.push(
                  context,
                  MaterialPageRoute(builder: (_) => const LoginScreen()),
                );
              },
            ),
        ],
      ),
    );
  }
}
```

### 5. `mobile/lib/screens/home_screen.dart`

```dart
import 'package:flutter/material.dart';
import 'package:pacil_event_hub/screens/event_form_screen.dart';
import 'package:pacil_event_hub/screens/event_list_screen.dart';
import 'package:pacil_event_hub/screens/login_screen.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:pacil_event_hub/widgets/auth_guard.dart';
import 'package:pacil_event_hub/widgets/info_card.dart';
import 'package:pacil_event_hub/widgets/item_card.dart';
import 'package:pacil_event_hub/widgets/left_drawer.dart';
import 'package:provider/provider.dart';

class HomeScreen extends StatelessWidget {
  final String studentName;
  final String studentNpm;
  final String studentClass;

  const HomeScreen({
    super.key,
    this.studentName = 'Burhanuddin Fasilkom',
    this.studentNpm = '2506000001',
    this.studentClass = 'PBP B',
  });

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthState>();
    final theme = Theme.of(context);

    final items = <ItemHomepage>[
      ItemHomepage(
        name: 'Daftar Acara',
        icon: Icons.event_note,
        color: const Color(0xFF1E3A5F),
        onTap: () {
          Navigator.push(
            context,
            MaterialPageRoute(builder: (_) => const EventListScreen()),
          );
        },
      ),
      ItemHomepage(
        name: 'Tambah Acara',
        icon: Icons.add_box_outlined,
        color: const Color(0xFF2B6CB0),
        onTap: () async {
          if (!await ensureLoggedIn(context)) {
            return;
          }
          if (!context.mounted) return;
          Navigator.push(
            context,
            MaterialPageRoute(builder: (_) => const EventFormScreen()),
          );
        },
      ),
      if (auth.isLoggedIn)
        ItemHomepage(
          name: 'Keluar',
          icon: Icons.logout,
          color: const Color(0xFFC53030),
          onTap: () async {
            await context.read<AuthState>().logout();
          },
        )
      else
        ItemHomepage(
          name: 'Masuk',
          icon: Icons.login,
          color: const Color(0xFF2F855A),
          onTap: () {
            Navigator.push(
              context,
              MaterialPageRoute(builder: (_) => const LoginScreen()),
            );
          },
        ),
    ];

    return Scaffold(
      appBar: AppBar(title: const Text('Pacil Event Hub')),
      drawer: const LeftDrawer(),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Row(
                children: [
                  Expanded(
                    child: InfoCard(title: 'Nama', content: studentName),
                  ),
                  const SizedBox(width: 8),
                  Expanded(
                    child: InfoCard(title: 'NPM', content: studentNpm),
                  ),
                  const SizedBox(width: 8),
                  Expanded(
                    child: InfoCard(title: 'Kelas', content: studentClass),
                  ),
                ],
              ),
              const SizedBox(height: 16),
              Container(
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(
                  color: theme.colorScheme.primaryContainer.withValues(
                    alpha: 0.45,
                  ),
                  borderRadius: BorderRadius.circular(14),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Selamat datang di Pacil Event Hub',
                      style: theme.textTheme.titleMedium?.copyWith(
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 6),
                    Text(
                      auth.isLoggedIn
                          ? 'Masuk sebagai ${auth.username}. Anda dapat membuat acara dan melakukan RSVP.'
                          : 'Mode Tamu — masuk terlebih dahulu untuk menambahkan acara atau melakukan RSVP.',
                      style: theme.textTheme.bodyMedium,
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 20),
              Text(
                'Menu Utama',
                style: theme.textTheme.titleMedium?.copyWith(
                  fontWeight: FontWeight.w700,
                ),
              ),
              const SizedBox(height: 12),
              GridView.count(
                crossAxisCount: 3,
                crossAxisSpacing: 10,
                mainAxisSpacing: 10,
                childAspectRatio: 0.92,
                shrinkWrap: true,
                physics: const NeverScrollableScrollPhysics(),
                children: items.map((item) => ItemCard(item: item)).toList(),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
```

### 6. `mobile/lib/models/campus_event.dart`

```dart
import 'package:json_annotation/json_annotation.dart';

part 'campus_event.g.dart';

@JsonSerializable(fieldRename: FieldRename.snake)
class CampusEvent {
  @JsonKey(includeToJson: false)
  final String? id;

  final String title;
  final String organizer;
  final String category;
  final String location;
  final String eventDate;
  final int capacity;
  final String description;
  final String? registrationUrl;

  @JsonKey(defaultValue: false)
  final bool isFeatured;

  @JsonKey(defaultValue: '', includeToJson: false)
  final String ownerUsername;

  @JsonKey(defaultValue: 0, includeToJson: false)
  final int rsvpCount;

  @JsonKey(defaultValue: false, includeToJson: false)
  final bool isRsvped;

  @JsonKey(includeToJson: false)
  final String? createdAt;

  const CampusEvent({
    this.id,
    required this.title,
    required this.organizer,
    required this.category,
    required this.location,
    required this.eventDate,
    required this.capacity,
    required this.description,
    this.registrationUrl,
    this.isFeatured = false,
    this.ownerUsername = '',
    this.rsvpCount = 0,
    this.isRsvped = false,
    this.createdAt,
  });

  String get categoryLabel {
    switch (category.toLowerCase()) {
      case 'workshop':
        return 'Workshop';
      case 'seminar':
        return 'Seminar';
      case 'asistensi':
        return 'Asistensi';
      case 'kompetisi':
        return 'Kompetisi';
      default:
        return category.isEmpty
            ? 'Umum'
            : '${category[0].toUpperCase()}${category.substring(1)}';
    }
  }

  factory CampusEvent.fromJson(Map<String, dynamic> json) =>
      _$CampusEventFromJson(json);

  Map<String, dynamic> toJson() => _$CampusEventToJson(this);
}
```

Setelah menyimpan file ini, jalankan `dart run build_runner build` dari direktori `mobile/` untuk membentuk `lib/models/campus_event.g.dart`.

### 7. `mobile/lib/services/api_client.dart`

```dart
import 'dart:convert';

import 'package:http/http.dart' as http;
import 'package:pacil_event_hub/config/api_config.dart';
import 'package:pacil_event_hub/models/campus_event.dart';

class ApiException implements Exception {
  final int? statusCode;
  final String message;

  const ApiException(this.message, {this.statusCode});

  @override
  String toString() => 'ApiException($statusCode): $message';
}

class AuthTokenResult {
  final String token;
  final String username;

  const AuthTokenResult({required this.token, required this.username});
}

class RsvpResult {
  final bool isRsvped;
  final int rsvpCount;

  const RsvpResult({required this.isRsvped, required this.rsvpCount});
}

class ApiClient {
  final String baseUrl;
  final http.Client _httpClient;

  ApiClient({String? baseUrl, http.Client? httpClient})
    : baseUrl = (baseUrl ?? ApiConfig.baseUrl).replaceAll(RegExp(r'/$'), ''),
      _httpClient = httpClient ?? http.Client();

  Uri _buildUri(String path, [Map<String, String>? queryParameters]) {
    final normalizedPath = path.startsWith('/') ? path : '/$path';
    final uri = Uri.parse('$baseUrl$normalizedPath');
    if (queryParameters == null || queryParameters.isEmpty) {
      return uri;
    }
    return uri.replace(queryParameters: queryParameters);
  }

  Map<String, String> _headers({String? token, bool jsonBody = false}) {
    final headers = <String, String>{'Accept': 'application/json'};
    if (jsonBody) {
      headers['Content-Type'] = 'application/json; charset=UTF-8';
    }
    if (token != null && token.isNotEmpty) {
      headers['Authorization'] = 'Token $token';
    }
    return headers;
  }

  Future<List<CampusEvent>> fetchEvents({
    String? search,
    String? category,
    String? token,
  }) async {
    final query = <String, String>{};
    if (search != null && search.trim().isNotEmpty) {
      query['search'] = search.trim();
    }
    if (category != null &&
        category.trim().isNotEmpty &&
        category.trim().toLowerCase() != 'all') {
      query['category'] = category.trim().toLowerCase();
    }

    final response = await _httpClient.get(
      _buildUri('/api/v1/events/', query),
      headers: _headers(token: token),
    );

    if (response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Gagal memuat daftar acara (${response.statusCode}).',
        ),
        statusCode: response.statusCode,
      );
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! List) {
      throw const ApiException('Format respons daftar acara tidak valid.');
    }

    return decoded
        .whereType<Map<String, dynamic>>()
        .map(CampusEvent.fromJson)
        .toList();
  }

  Future<CampusEvent> createEvent(
    CampusEvent event, {
    required String token,
  }) async {
    final response = await _httpClient.post(
      _buildUri('/api/v1/events/'),
      headers: _headers(token: token, jsonBody: true),
      body: jsonEncode(event.toJson()),
    );

    if (response.statusCode != 201 && response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Gagal menyimpan acara (${response.statusCode}).',
        ),
        statusCode: response.statusCode,
      );
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! Map<String, dynamic>) {
      throw const ApiException('Format respons pembuatan acara tidak valid.');
    }
    return CampusEvent.fromJson(decoded);
  }

  Future<RsvpResult> toggleRsvp(String eventId, {required String token}) async {
    final response = await _httpClient.post(
      _buildUri('/api/v1/events/$eventId/rsvp/'),
      headers: _headers(token: token),
    );

    if (response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Gagal memperbarui status RSVP (${response.statusCode}).',
        ),
        statusCode: response.statusCode,
      );
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! Map<String, dynamic>) {
      throw const ApiException('Format respons RSVP tidak valid.');
    }

    return RsvpResult(
      isRsvped: decoded['is_rsvped'] as bool? ?? false,
      rsvpCount: (decoded['rsvp_count'] as num?)?.toInt() ?? 0,
    );
  }

  Future<AuthTokenResult> obtainToken({
    required String username,
    required String password,
  }) async {
    final response = await _httpClient.post(
      _buildUri('/api/v1/auth/token/'),
      headers: _headers(jsonBody: true),
      body: jsonEncode({'username': username, 'password': password}),
    );

    if (response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Username atau password tidak valid.',
        ),
        statusCode: response.statusCode,
      );
    }

    final decoded = jsonDecode(response.body);
    if (decoded is! Map<String, dynamic> ||
        decoded['token'] is! String ||
        decoded['username'] is! String) {
      throw const ApiException('Respons autentikasi dari server tidak valid.');
    }

    return AuthTokenResult(
      token: decoded['token'] as String,
      username: decoded['username'] as String,
    );
  }

  Future<void> logout({required String token}) async {
    final response = await _httpClient.post(
      _buildUri('/api/v1/auth/logout/'),
      headers: _headers(token: token),
    );

    if (response.statusCode != 204 && response.statusCode != 200) {
      throw ApiException(
        _extractErrorMessage(
          response.body,
          fallback: 'Gagal mencabut token sesi (${response.statusCode}).',
        ),
        statusCode: response.statusCode,
      );
    }
  }

  String _extractErrorMessage(String body, {required String fallback}) {
    if (body.trim().isEmpty) {
      return fallback;
    }
    try {
      final decoded = jsonDecode(body);
      if (decoded is Map<String, dynamic>) {
        final detail = decoded['detail'];
        if (detail is String && detail.isNotEmpty) {
          return detail;
        }
        for (final entry in decoded.entries) {
          final value = entry.value;
          if (value is List && value.isNotEmpty) {
            return '${entry.key}: ${value.first}';
          }
          if (value is String && value.isNotEmpty) {
            return '${entry.key}: $value';
          }
        }
      }
    } on FormatException {
      return fallback;
    }
    return fallback;
  }
}
```

### 8. `mobile/lib/services/auth_state.dart`

```dart
import 'package:flutter/foundation.dart';
import 'package:pacil_event_hub/services/api_client.dart';

class AuthState extends ChangeNotifier {
  final ApiClient _apiClient;
  String? _token;
  String? _username;

  AuthState(this._apiClient, {String? initialToken, String? initialUsername})
    : _token = initialToken,
      _username = initialUsername;

  String? get token => _token;
  String? get username => _username;
  bool get isLoggedIn => _token != null && _token!.isNotEmpty;

  Future<void> login({
    required String username,
    required String password,
  }) async {
    final result = await _apiClient.obtainToken(
      username: username,
      password: password,
    );
    _token = result.token;
    _username = result.username;
    notifyListeners();
  }

  Future<void> logout() async {
    final currentToken = _token;
    if (currentToken == null || currentToken.isEmpty) {
      _token = null;
      _username = null;
      notifyListeners();
      return;
    }

    try {
      await _apiClient.logout(token: currentToken);
    } on ApiException {
      // Tetap hapus sesi lokal meskipun token sudah kedaluwarsa di server.
    } finally {
      _token = null;
      _username = null;
      notifyListeners();
    }
  }
}
```

### 9. `mobile/lib/screens/login_screen.dart`

```dart
import 'package:flutter/material.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final _formKey = GlobalKey<FormState>();
  final _usernameController = TextEditingController();
  final _passwordController = TextEditingController();
  bool _obscurePassword = true;
  bool _isSubmitting = false;

  @override
  void dispose() {
    _usernameController.dispose();
    _passwordController.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    if (!(_formKey.currentState?.validate() ?? false)) {
      return;
    }

    setState(() => _isSubmitting = true);
    final username = _usernameController.text.trim();
    final password = _passwordController.text;

    try {
      await context.read<AuthState>().login(
        username: username,
        password: password,
      );
      if (!mounted) return;
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          SnackBar(content: Text('Berhasil masuk sebagai $username')),
        );
      if (Navigator.canPop(context)) {
        Navigator.pop(context, true);
      }
    } on ApiException catch (e) {
      if (!mounted) return;
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(SnackBar(content: Text(e.message)));
    } catch (_) {
      if (!mounted) return;
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          const SnackBar(
            content: Text('Tidak dapat terhubung ke server autentikasi.'),
          ),
        );
    } finally {
      if (mounted) {
        setState(() => _isSubmitting = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Masuk Akun')),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text(
                  'Masuk ke Pacil Event Hub',
                  style: theme.textTheme.headlineSmall?.copyWith(
                    fontWeight: FontWeight.bold,
                  ),
                ),
                const SizedBox(height: 6),
                Text(
                  'Gunakan akun Django untuk menambahkan acara baru dan mengelola RSVP.',
                  style: theme.textTheme.bodyMedium,
                ),
                const SizedBox(height: 20),
                TextFormField(
                  key: const Key('login_username'),
                  controller: _usernameController,
                  textInputAction: TextInputAction.next,
                  decoration: const InputDecoration(
                    labelText: 'Username',
                    prefixIcon: Icon(Icons.person_outline),
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().isEmpty) {
                      return 'Username wajib diisi.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('login_password'),
                  controller: _passwordController,
                  obscureText: _obscurePassword,
                  decoration: InputDecoration(
                    labelText: 'Password',
                    prefixIcon: const Icon(Icons.lock_outline),
                    border: const OutlineInputBorder(),
                    suffixIcon: IconButton(
                      icon: Icon(
                        _obscurePassword
                            ? Icons.visibility_outlined
                            : Icons.visibility_off_outlined,
                      ),
                      onPressed: () {
                        setState(() => _obscurePassword = !_obscurePassword);
                      },
                    ),
                  ),
                  validator: (value) {
                    if (value == null || value.isEmpty) {
                      return 'Password wajib diisi.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 20),
                ElevatedButton(
                  key: const Key('login_submit_button'),
                  onPressed: _isSubmitting ? null : _submit,
                  style: ElevatedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 14),
                  ),
                  child: _isSubmitting
                      ? const SizedBox(
                          height: 18,
                          width: 18,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : const Text('Masuk'),
                ),
                const SizedBox(height: 20),
                Card(
                  color: theme.colorScheme.surfaceContainerHighest.withValues(
                    alpha: 0.5,
                  ),
                  child: const Padding(
                    padding: EdgeInsets.all(14),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'Akun Demo Lokal (hasil seed_data):',
                          style: TextStyle(fontWeight: FontWeight.w600),
                        ),
                        SizedBox(height: 4),
                        Text('• burhan / pbp2026!'),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
```

### 10. `mobile/lib/screens/event_form_screen.dart`

```dart
import 'package:flutter/material.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:pacil_event_hub/widgets/auth_guard.dart';
import 'package:pacil_event_hub/widgets/left_drawer.dart';
import 'package:provider/provider.dart';

class EventFormScreen extends StatefulWidget {
  const EventFormScreen({super.key});

  @override
  State<EventFormScreen> createState() => _EventFormScreenState();
}

class _EventFormScreenState extends State<EventFormScreen> {
  final _formKey = GlobalKey<FormState>();
  final _titleController = TextEditingController();
  final _organizerController = TextEditingController();
  final _locationController = TextEditingController();
  final _dateController = TextEditingController();
  final _capacityController = TextEditingController(text: '50');
  final _descriptionController = TextEditingController();
  final _urlController = TextEditingController();

  String _selectedCategory = 'workshop';
  bool _isFeatured = false;
  bool _isSubmitting = false;

  static const _categories = <Map<String, String>>[
    {'value': 'workshop', 'label': 'Workshop'},
    {'value': 'seminar', 'label': 'Seminar'},
    {'value': 'asistensi', 'label': 'Asistensi'},
    {'value': 'kompetisi', 'label': 'Kompetisi'},
  ];

  @override
  void dispose() {
    _titleController.dispose();
    _organizerController.dispose();
    _locationController.dispose();
    _dateController.dispose();
    _capacityController.dispose();
    _descriptionController.dispose();
    _urlController.dispose();
    super.dispose();
  }

  Future<void> _pickDate() async {
    final now = DateTime.now();
    final initial = DateTime.tryParse(_dateController.text.trim()) ?? now;
    final picked = await showDatePicker(
      context: context,
      initialDate: initial,
      firstDate: DateTime(2024),
      lastDate: DateTime(2030),
    );
    if (picked == null || !mounted) return;
    final yyyy = picked.year.toString().padLeft(4, '0');
    final mm = picked.month.toString().padLeft(2, '0');
    final dd = picked.day.toString().padLeft(2, '0');
    _dateController.text = '$yyyy-$mm-$dd';
  }

  String? _validateDate(String? value) {
    final raw = value?.trim() ?? '';
    if (raw.isEmpty) {
      return 'Tanggal acara wajib diisi.';
    }
    final match = RegExp(r'^(\d{4})-(\d{2})-(\d{2})$').firstMatch(raw);
    if (match == null) {
      return 'Format tanggal harus YYYY-MM-DD.';
    }
    final year = int.parse(match.group(1)!);
    final month = int.parse(match.group(2)!);
    final day = int.parse(match.group(3)!);
    final parsed = DateTime(year, month, day);
    if (parsed.year != year || parsed.month != month || parsed.day != day) {
      return 'Tanggal kalender tidak valid.';
    }
    return null;
  }

  Future<void> _showSummaryDialog(CampusEvent created) {
    return showDialog<void>(
      context: context,
      builder: (dialogContext) => AlertDialog(
        title: const Text('Acara Berhasil Dibuat'),
        content: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text('Judul: ${created.title}'),
              const SizedBox(height: 4),
              Text('Penyelenggara: ${created.organizer}'),
              const SizedBox(height: 4),
              Text('Kategori: ${created.categoryLabel}'),
              const SizedBox(height: 4),
              Text('Tanggal: ${created.eventDate}'),
              const SizedBox(height: 4),
              Text('Lokasi: ${created.location}'),
              const SizedBox(height: 4),
              Text('Kapasitas: ${created.capacity} peserta'),
            ],
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(dialogContext),
            child: const Text('Tutup'),
          ),
        ],
      ),
    );
  }

  Future<void> _submitForm() async {
    if (!(_formKey.currentState?.validate() ?? false)) {
      return;
    }

    final auth = context.read<AuthState>();
    final apiClient = context.read<ApiClient>();

    if (!auth.isLoggedIn) {
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          const SnackBar(
            content: Text('Silakan masuk terlebih dahulu untuk membuat acara.'),
          ),
        );
      await ensureLoggedIn(context);
      return;
    }

    final registrationUrl = _urlController.text.trim();
    final newEvent = CampusEvent(
      title: _titleController.text.trim(),
      organizer: _organizerController.text.trim(),
      category: _selectedCategory,
      location: _locationController.text.trim(),
      eventDate: _dateController.text.trim(),
      capacity: int.parse(_capacityController.text.trim()),
      description: _descriptionController.text.trim(),
      registrationUrl: registrationUrl.isEmpty ? null : registrationUrl,
      isFeatured: _isFeatured,
    );

    setState(() => _isSubmitting = true);
    try {
      final created = await apiClient.createEvent(newEvent, token: auth.token!);
      if (!mounted) return;
      setState(() => _isSubmitting = false);
      await _showSummaryDialog(created);
      if (!mounted) return;
      if (Navigator.canPop(context)) {
        Navigator.pop(context, true);
      }
    } on ApiException catch (e) {
      if (!mounted) return;
      setState(() => _isSubmitting = false);
      if (e.statusCode == 401) {
        await auth.logout();
        if (!mounted) return;
        ScaffoldMessenger.of(context)
          ..hideCurrentSnackBar()
          ..showSnackBar(
            const SnackBar(
              content: Text('Sesi telah berakhir. Silakan masuk kembali.'),
            ),
          );
        await ensureLoggedIn(context);
        return;
      }
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(SnackBar(content: Text(e.message)));
    } catch (_) {
      if (!mounted) return;
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          const SnackBar(content: Text('Gagal mengirim data acara ke server.')),
        );
    } finally {
      if (mounted && _isSubmitting) {
        setState(() => _isSubmitting = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Tambah Acara Baru')),
      drawer: const LeftDrawer(),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                TextFormField(
                  key: const Key('field_title'),
                  controller: _titleController,
                  decoration: const InputDecoration(
                    labelText: 'Judul Acara',
                    hintText: 'Contoh: Workshop Flutter State Management',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    final trimmed = value?.trim() ?? '';
                    if (trimmed.isEmpty) {
                      return 'Judul acara wajib diisi.';
                    }
                    if (trimmed.length < 3) {
                      return 'Judul acara minimal 3 karakter.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_organizer'),
                  controller: _organizerController,
                  decoration: const InputDecoration(
                    labelText: 'Penyelenggara',
                    hintText: 'Contoh: RISTEK Fasilkom UI',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().isEmpty) {
                      return 'Penyelenggara wajib diisi.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                DropdownButtonFormField<String>(
                  key: const Key('field_category'),
                  initialValue: _selectedCategory,
                  decoration: const InputDecoration(
                    labelText: 'Kategori',
                    border: OutlineInputBorder(),
                  ),
                  items: _categories
                      .map(
                        (cat) => DropdownMenuItem<String>(
                          value: cat['value'],
                          child: Text(cat['label']!),
                        ),
                      )
                      .toList(),
                  onChanged: (value) {
                    if (value != null) {
                      setState(() => _selectedCategory = value);
                    }
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_location'),
                  controller: _locationController,
                  decoration: const InputDecoration(
                    labelText: 'Lokasi',
                    hintText: 'Contoh: Lab 1102 Gedung Baru Fasilkom UI',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    if (value == null || value.trim().isEmpty) {
                      return 'Lokasi acara wajib diisi.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_event_date'),
                  controller: _dateController,
                  decoration: InputDecoration(
                    labelText: 'Tanggal Acara (YYYY-MM-DD)',
                    hintText: '2026-12-20',
                    border: const OutlineInputBorder(),
                    suffixIcon: IconButton(
                      tooltip: 'Pilih Tanggal',
                      icon: const Icon(Icons.calendar_today_outlined),
                      onPressed: _pickDate,
                    ),
                  ),
                  validator: _validateDate,
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_capacity'),
                  controller: _capacityController,
                  keyboardType: TextInputType.number,
                  decoration: const InputDecoration(
                    labelText: 'Kapasitas Peserta',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    final parsed = int.tryParse(value?.trim() ?? '');
                    if (parsed == null || parsed <= 0) {
                      return 'Kapasitas harus berupa angka lebih dari 0.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_description'),
                  controller: _descriptionController,
                  maxLines: 4,
                  decoration: const InputDecoration(
                    labelText: 'Deskripsi Acara',
                    hintText: 'Tuliskan ringkasan materi atau agenda acara...',
                    border: OutlineInputBorder(),
                    alignLabelWithHint: true,
                  ),
                  validator: (value) {
                    final trimmed = value?.trim() ?? '';
                    if (trimmed.isEmpty) {
                      return 'Deskripsi acara wajib diisi.';
                    }
                    if (trimmed.length < 10) {
                      return 'Deskripsi acara minimal 10 karakter.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 14),
                TextFormField(
                  key: const Key('field_registration_url'),
                  controller: _urlController,
                  keyboardType: TextInputType.url,
                  decoration: const InputDecoration(
                    labelText: 'Tautan Registrasi (Opsional)',
                    hintText: 'https://pbp.cs.ui.ac.id/',
                    border: OutlineInputBorder(),
                  ),
                  validator: (value) {
                    final trimmed = value?.trim() ?? '';
                    if (trimmed.isEmpty) {
                      return null;
                    }
                    final uri = Uri.tryParse(trimmed);
                    if (uri == null ||
                        (uri.scheme != 'http' && uri.scheme != 'https') ||
                        uri.host.isEmpty) {
                      return 'Tautan registrasi harus diawali http:// atau https://.';
                    }
                    return null;
                  },
                ),
                const SizedBox(height: 8),
                SwitchListTile(
                  key: const Key('field_is_featured'),
                  contentPadding: EdgeInsets.zero,
                  title: const Text('Tandai sebagai acara unggulan'),
                  value: _isFeatured,
                  onChanged: (value) {
                    setState(() => _isFeatured = value);
                  },
                ),
                const SizedBox(height: 16),
                ElevatedButton(
                  key: const Key('submit_event_button'),
                  onPressed: _isSubmitting ? null : _submitForm,
                  style: ElevatedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 14),
                  ),
                  child: _isSubmitting
                      ? const SizedBox(
                          height: 18,
                          width: 18,
                          child: CircularProgressIndicator(strokeWidth: 2),
                        )
                      : const Text('Simpan Acara'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
```

### 11. `mobile/lib/screens/event_list_screen.dart`

```dart
import 'package:flutter/material.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/screens/event_detail_screen.dart';
import 'package:pacil_event_hub/screens/event_form_screen.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:pacil_event_hub/widgets/auth_guard.dart';
import 'package:pacil_event_hub/widgets/left_drawer.dart';
import 'package:provider/provider.dart';

class EventListScreen extends StatefulWidget {
  const EventListScreen({super.key});

  @override
  State<EventListScreen> createState() => _EventListScreenState();
}

class _EventListScreenState extends State<EventListScreen> {
  late Future<List<CampusEvent>> _eventsFuture;
  final TextEditingController _searchController = TextEditingController();
  String _selectedCategory = 'all';

  static const _categoryOptions = <Map<String, String>>[
    {'value': 'all', 'label': 'Semua'},
    {'value': 'workshop', 'label': 'Workshop'},
    {'value': 'seminar', 'label': 'Seminar'},
    {'value': 'asistensi', 'label': 'Asistensi'},
    {'value': 'kompetisi', 'label': 'Kompetisi'},
  ];

  @override
  void initState() {
    super.initState();
    _eventsFuture = _fetchEvents();
  }

  @override
  void dispose() {
    _searchController.dispose();
    super.dispose();
  }

  Future<List<CampusEvent>> _fetchEvents() {
    final apiClient = context.read<ApiClient>();
    final auth = context.read<AuthState>();
    return apiClient.fetchEvents(
      search: _searchController.text,
      category: _selectedCategory == 'all' ? null : _selectedCategory,
      token: auth.token,
    );
  }

  void _reloadEvents() {
    setState(() {
      _eventsFuture = _fetchEvents();
    });
  }

  Future<void> _handleRefresh() async {
    final nextFuture = _fetchEvents();
    setState(() {
      _eventsFuture = nextFuture;
    });
    try {
      await nextFuture;
    } catch (_) {
      // Error UI ditangani oleh FutureBuilder agar tidak melempar unhandled exception.
    }
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return Scaffold(
      appBar: AppBar(title: const Text('Daftar Acara Kampus')),
      drawer: const LeftDrawer(),
      floatingActionButton: FloatingActionButton(
        key: const Key('fab_add_event'),
        tooltip: 'Tambah Acara',
        onPressed: () async {
          if (!await ensureLoggedIn(context)) {
            return;
          }
          if (!context.mounted) return;
          final created = await Navigator.push<bool>(
            context,
            MaterialPageRoute(builder: (_) => const EventFormScreen()),
          );
          if (created == true && mounted) {
            _reloadEvents();
          }
        },
        child: const Icon(Icons.add),
      ),
      body: SafeArea(
        child: Column(
          children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
              child: TextField(
                key: const Key('search_events_field'),
                controller: _searchController,
                textInputAction: TextInputAction.search,
                decoration: InputDecoration(
                  hintText: 'Cari judul, penyelenggara, atau lokasi...',
                  prefixIcon: const Icon(Icons.search),
                  suffixIcon: _searchController.text.isNotEmpty
                      ? IconButton(
                          tooltip: 'Hapus pencarian',
                          icon: const Icon(Icons.clear),
                          onPressed: () {
                            _searchController.clear();
                            _reloadEvents();
                          },
                        )
                      : null,
                  border: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                  isDense: true,
                ),
                onChanged: (_) => _reloadEvents(),
                onSubmitted: (_) => _reloadEvents(),
              ),
            ),
            SizedBox(
              height: 44,
              child: ListView.separated(
                padding: const EdgeInsets.symmetric(horizontal: 16),
                scrollDirection: Axis.horizontal,
                itemCount: _categoryOptions.length,
                separatorBuilder: (_, _) => const SizedBox(width: 8),
                itemBuilder: (context, index) {
                  final option = _categoryOptions[index];
                  final isSelected = _selectedCategory == option['value'];
                  return ChoiceChip(
                    label: Text(option['label']!),
                    selected: isSelected,
                    onSelected: (_) {
                      setState(() {
                        _selectedCategory = option['value']!;
                        _eventsFuture = _fetchEvents();
                      });
                    },
                  );
                },
              ),
            ),
            const SizedBox(height: 6),
            Expanded(
              child: FutureBuilder<List<CampusEvent>>(
                future: _eventsFuture,
                builder: (context, snapshot) {
                  if (snapshot.connectionState == ConnectionState.waiting) {
                    return const Center(child: CircularProgressIndicator());
                  }

                  if (snapshot.hasError) {
                    final error = snapshot.error;
                    final errorMessage = error is ApiException
                        ? error.message
                        : 'Gagal memuat daftar acara dari server.';
                    return Center(
                      child: Padding(
                        padding: const EdgeInsets.all(24),
                        child: Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            Icon(
                              Icons.cloud_off_outlined,
                              size: 48,
                              color: theme.colorScheme.error,
                            ),
                            const SizedBox(height: 12),
                            Text(
                              errorMessage,
                              textAlign: TextAlign.center,
                              style: theme.textTheme.bodyMedium,
                            ),
                            const SizedBox(height: 16),
                            ElevatedButton.icon(
                              key: const Key('retry_button'),
                              onPressed: _reloadEvents,
                              icon: const Icon(Icons.refresh),
                              label: const Text('Coba Lagi'),
                            ),
                          ],
                        ),
                      ),
                    );
                  }

                  final events = snapshot.data ?? const <CampusEvent>[];
                  if (events.isEmpty) {
                    return RefreshIndicator(
                      onRefresh: _handleRefresh,
                      child: ListView(
                        physics: const AlwaysScrollableScrollPhysics(),
                        children: const [
                          SizedBox(height: 120),
                          Center(
                            child: Padding(
                              padding: EdgeInsets.symmetric(horizontal: 24),
                              child: Text(
                                'Belum ada acara yang ditemukan.',
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        ],
                      ),
                    );
                  }

                  return RefreshIndicator(
                    onRefresh: _handleRefresh,
                    child: ListView.builder(
                      physics: const AlwaysScrollableScrollPhysics(),
                      padding: const EdgeInsets.fromLTRB(16, 4, 16, 84),
                      itemCount: events.length,
                      itemBuilder: (context, index) {
                        final event = events[index];
                        return Card(
                          margin: const EdgeInsets.symmetric(vertical: 6),
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(14),
                          ),
                          child: InkWell(
                            borderRadius: BorderRadius.circular(14),
                            onTap: () async {
                              await Navigator.push(
                                context,
                                MaterialPageRoute(
                                  builder: (_) =>
                                      EventDetailScreen(event: event),
                                ),
                              );
                              if (mounted) {
                                _reloadEvents();
                              }
                            },
                            child: Padding(
                              padding: const EdgeInsets.all(14),
                              child: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Row(
                                    children: [
                                      Container(
                                        padding: const EdgeInsets.symmetric(
                                          horizontal: 8,
                                          vertical: 4,
                                        ),
                                        decoration: BoxDecoration(
                                          color: theme
                                              .colorScheme
                                              .primaryContainer,
                                          borderRadius: BorderRadius.circular(
                                            8,
                                          ),
                                        ),
                                        child: Text(
                                          event.categoryLabel,
                                          style: theme.textTheme.labelSmall
                                              ?.copyWith(
                                                fontWeight: FontWeight.w700,
                                              ),
                                        ),
                                      ),
                                      if (event.isFeatured) ...[
                                        const SizedBox(width: 6),
                                        Container(
                                          padding: const EdgeInsets.symmetric(
                                            horizontal: 8,
                                            vertical: 4,
                                          ),
                                          decoration: BoxDecoration(
                                            color: theme
                                                .colorScheme
                                                .tertiaryContainer,
                                            borderRadius: BorderRadius.circular(
                                              8,
                                            ),
                                          ),
                                          child: Text(
                                            'Unggulan',
                                            style: theme.textTheme.labelSmall
                                                ?.copyWith(
                                                  fontWeight: FontWeight.w700,
                                                ),
                                          ),
                                        ),
                                      ],
                                      const Spacer(),
                                      Text(
                                        '${event.rsvpCount}/${event.capacity} RSVP',
                                        style: theme.textTheme.labelMedium
                                            ?.copyWith(
                                              color: theme.colorScheme.primary,
                                              fontWeight: FontWeight.w600,
                                            ),
                                      ),
                                    ],
                                  ),
                                  const SizedBox(height: 8),
                                  Text(
                                    event.title,
                                    style: theme.textTheme.titleMedium
                                        ?.copyWith(fontWeight: FontWeight.bold),
                                  ),
                                  const SizedBox(height: 6),
                                  Text(
                                    '${event.organizer} • ${event.eventDate}',
                                    style: theme.textTheme.bodySmall?.copyWith(
                                      color: theme.colorScheme.onSurfaceVariant,
                                    ),
                                  ),
                                  const SizedBox(height: 2),
                                  Text(
                                    event.location,
                                    style: theme.textTheme.bodySmall,
                                  ),
                                ],
                              ),
                            ),
                          ),
                        );
                      },
                    ),
                  );
                },
              ),
            ),
          ],
        ),
      ),
    );
  }
}
```

### 12. `mobile/lib/screens/event_detail_screen.dart`

```dart
import 'package:flutter/material.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:pacil_event_hub/widgets/auth_guard.dart';
import 'package:provider/provider.dart';

class EventDetailScreen extends StatefulWidget {
  final CampusEvent event;

  const EventDetailScreen({super.key, required this.event});

  @override
  State<EventDetailScreen> createState() => _EventDetailScreenState();
}

class _EventDetailScreenState extends State<EventDetailScreen> {
  late bool _isRsvped;
  late int _rsvpCount;
  bool _isUpdatingRsvp = false;

  @override
  void initState() {
    super.initState();
    _isRsvped = widget.event.isRsvped;
    _rsvpCount = widget.event.rsvpCount;
  }

  Future<void> _handleToggleRsvp() async {
    final auth = context.read<AuthState>();
    final apiClient = context.read<ApiClient>();

    if (!auth.isLoggedIn) {
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          const SnackBar(
            content: Text('Silakan masuk terlebih dahulu untuk RSVP.'),
          ),
        );
      await ensureLoggedIn(context);
      return;
    }

    final eventId = widget.event.id;
    if (eventId == null || eventId.isEmpty) {
      return;
    }

    setState(() => _isUpdatingRsvp = true);
    try {
      final result = await apiClient.toggleRsvp(eventId, token: auth.token!);
      if (!mounted) return;
      setState(() {
        _isRsvped = result.isRsvped;
        _rsvpCount = result.rsvpCount;
      });
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          SnackBar(
            content: Text(
              result.isRsvped
                  ? 'Berhasil mendaftar RSVP acara.'
                  : 'RSVP acara berhasil dibatalkan.',
            ),
          ),
        );
    } on ApiException catch (e) {
      if (!mounted) return;
      if (e.statusCode == 401) {
        await auth.logout();
        if (!mounted) return;
        ScaffoldMessenger.of(context)
          ..hideCurrentSnackBar()
          ..showSnackBar(
            const SnackBar(
              content: Text('Sesi telah berakhir. Silakan masuk kembali.'),
            ),
          );
        await ensureLoggedIn(context);
        return;
      }
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(SnackBar(content: Text(e.message)));
    } catch (_) {
      if (!mounted) return;
      ScaffoldMessenger.of(context)
        ..hideCurrentSnackBar()
        ..showSnackBar(
          const SnackBar(
            content: Text('Gagal memproses RSVP. Coba lagi nanti.'),
          ),
        );
    } finally {
      if (mounted) {
        setState(() => _isUpdatingRsvp = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final event = widget.event;
    final theme = Theme.of(context);
    final registrationUrl = event.registrationUrl?.trim();

    return Scaffold(
      appBar: AppBar(title: const Text('Detail Acara')),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  Chip(
                    label: Text(event.categoryLabel),
                    backgroundColor: theme.colorScheme.primaryContainer,
                  ),
                  if (event.isFeatured)
                    Chip(
                      avatar: const Icon(Icons.star, size: 16),
                      label: const Text('Unggulan'),
                      backgroundColor: theme.colorScheme.tertiaryContainer,
                    ),
                ],
              ),
              const SizedBox(height: 12),
              Text(
                event.title,
                style: theme.textTheme.headlineSmall?.copyWith(
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 16),
              _MetaRow(
                icon: Icons.groups_outlined,
                label: 'Penyelenggara',
                value: event.organizer,
              ),
              _MetaRow(
                icon: Icons.calendar_today_outlined,
                label: 'Tanggal',
                value: event.eventDate,
              ),
              _MetaRow(
                icon: Icons.location_on_outlined,
                label: 'Lokasi',
                value: event.location,
              ),
              _MetaRow(
                icon: Icons.people_outline,
                label: 'Peserta RSVP',
                value: '$_rsvpCount / ${event.capacity} peserta',
              ),
              if (event.ownerUsername.isNotEmpty)
                _MetaRow(
                  icon: Icons.person_outline,
                  label: 'Dipublikasikan oleh',
                  value: event.ownerUsername,
                ),
              if (registrationUrl != null && registrationUrl.isNotEmpty)
                _MetaRow(
                  icon: Icons.link,
                  label: 'Tautan Registrasi',
                  value: registrationUrl,
                ),
              const Divider(height: 28),
              Text(
                'Deskripsi Acara',
                style: theme.textTheme.titleMedium?.copyWith(
                  fontWeight: FontWeight.w700,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                event.description,
                style: theme.textTheme.bodyMedium?.copyWith(height: 1.5),
              ),
              const SizedBox(height: 24),
              ElevatedButton.icon(
                key: const Key('rsvp_button'),
                onPressed: _isUpdatingRsvp ? null : _handleToggleRsvp,
                icon: _isUpdatingRsvp
                    ? const SizedBox(
                        width: 18,
                        height: 18,
                        child: CircularProgressIndicator(strokeWidth: 2),
                      )
                    : Icon(
                        _isRsvped
                            ? Icons.event_available
                            : Icons.how_to_reg_outlined,
                      ),
                label: Text(_isRsvped ? 'Batalkan RSVP' : 'Daftar RSVP'),
                style: ElevatedButton.styleFrom(
                  padding: const EdgeInsets.symmetric(vertical: 14),
                  backgroundColor: _isRsvped
                      ? theme.colorScheme.secondaryContainer
                      : theme.colorScheme.primary,
                  foregroundColor: _isRsvped
                      ? theme.colorScheme.onSecondaryContainer
                      : theme.colorScheme.onPrimary,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _MetaRow extends StatelessWidget {
  final IconData icon;
  final String label;
  final String value;

  const _MetaRow({
    required this.icon,
    required this.label,
    required this.value,
  });

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(icon, size: 20, color: theme.colorScheme.primary),
          const SizedBox(width: 10),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  label,
                  style: theme.textTheme.labelSmall?.copyWith(
                    color: theme.colorScheme.onSurfaceVariant,
                  ),
                ),
                Text(
                  value,
                  style: theme.textTheme.bodyMedium?.copyWith(
                    fontWeight: FontWeight.w500,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
```

### 13. `mobile/test/student_test.dart`

```dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pacil_event_hub/models/campus_event.dart';
import 'package:pacil_event_hub/screens/event_form_screen.dart';
import 'package:pacil_event_hub/services/api_client.dart';
import 'package:pacil_event_hub/services/auth_state.dart';
import 'package:provider/provider.dart';

void main() {
  group('Pengujian Mandiri Mahasiswa', () {
    test(
      'CampusEvent.fromJson menangani field opsional bernilai null dengan aman',
      () {
        final json = <String, dynamic>{
          'id': '22222222-2222-4222-8222-222222222222',
          'title': 'Klinik Kode Basdat',
          'organizer': 'Asdos Basdat',
          'category': 'asistensi',
          'location': 'Lab 1103',
          'event_date': '2026-12-18',
          'capacity': 45,
          'description': 'Pendalaman query SQL kompleks dan normalisasi.',
          'registration_url': null,
        };

        final event = CampusEvent.fromJson(json);

        expect(event.id, '22222222-2222-4222-8222-222222222222');
        expect(event.registrationUrl, isNull);
        expect(event.isFeatured, isFalse);
        expect(event.rsvpCount, 0);
        expect(event.categoryLabel, 'Asistensi');
      },
    );

    testWidgets(
      'EventFormScreen menampilkan pesan validasi saat form kosong dikirim',
      (tester) async {
        final apiClient = ApiClient(baseUrl: 'http://test.local');
        await tester.pumpWidget(
          MultiProvider(
            providers: [
              Provider<ApiClient>.value(value: apiClient),
              ChangeNotifierProvider<AuthState>(
                create: (_) => AuthState(apiClient),
              ),
            ],
            child: const MaterialApp(home: EventFormScreen()),
          ),
        );

        final submitButton = find.byKey(const Key('submit_event_button'));
        await tester.ensureVisible(submitButton);
        await tester.tap(submitButton);
        await tester.pump();

        expect(find.text('Judul acara wajib diisi.'), findsOneWidget);
        expect(find.text('Penyelenggara wajib diisi.'), findsOneWidget);
        expect(find.text('Deskripsi acara wajib diisi.'), findsOneWidget);
      },
    );
  });
}
```

### 14. Verifikasi Akhir

```bash
cd mobile
dart run build_runner build
dart format --output=none --set-exit-if-changed lib test
flutter analyze
flutter test

cd ..
python validate_quiz.py --check-backend
```

</details>
