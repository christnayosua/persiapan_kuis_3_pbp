import json
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.core import serializers
from tracker.models import StudyLog
from tracker.forms import StudyLogForm


# ==============================================================================
# TUGAS 2 (Bagian B): View show_logs
# ==============================================================================
# Fungsi ini bertugas mengambil seluruh data StudyLog dari database dan
# mengirimkannya bersama instance form kosong ke template 'tracker/index.html'.
#
# Context yang dikirimkan ke template minimal memuat:
# - 'logs': QuerySet seluruh objek StudyLog (disarankan diurutkan dari yang terbaru)
# - 'form': Instance baru dari StudyLogForm
# ==============================================================================
def show_logs(request):
    logs = StudyLog.objects.all().order_by('-created_at')
    form = StudyLogForm()

    context = {
        'logs': logs,
        'form': form,
    }
    return render(request, 'tracker/index.html', context)


# ==============================================================================
# TUGAS 3: View create_log (Create via ModelForm)
# ==============================================================================
# Fungsi ini menangani penambahan data baru saat form disubmit (metode POST).
# Alur:
# 1. Periksa apakah `request.method == 'POST'`.
# 2. Bind data form dengan `StudyLogForm(request.POST)`.
# 3. Validasi dengan `form.is_valid()`. Jika valid, panggil `form.save()`.
# 4. Redirect pengguna kembali ke named route 'tracker:show_logs'.
# ==============================================================================
def create_log(request):
    if request.method == 'POST':
        form = StudyLogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tracker:show_logs')

    return redirect('tracker:show_logs')


# ==============================================================================
# TUGAS 4 (Bagian A): View delete_log (Delete Data)
# ==============================================================================
# Fungsi ini menerima parameter `log_id`, mengambil objek StudyLog terkait,
# menghapusnya dari database, lalu me-redirect pengguna ke 'tracker:show_logs'.
# ==============================================================================
def delete_log(request, log_id):
    log = get_object_or_404(StudyLog, pk=log_id)
    log.delete()
    return redirect('tracker:show_logs')


# ==============================================================================
# TUGAS 4 (Bagian B): View logs_json (Data Delivery JSON)
# ==============================================================================
# Mengembalikan seluruh data StudyLog dalam format JSON (bisa menggunakan
# serializers.serialize('json', ...) atau JsonResponse).
# ==============================================================================
def logs_json(request):
    data = StudyLog.objects.all()
    return HttpResponse(
        serializers.serialize('json', data),
        content_type="application/json"
    )


# ==============================================================================
# AUTO-GRADER ENGINE (UI Penilaian Grade 100)
# ==============================================================================
# Halaman ini mengecek langsung implementasimu dan memberikan skor 0 s.d. 100!
# ==============================================================================
def grade_view(request):
    results = []
    total_score = 0

    # Pastikan test environment aktif agar client.get('/') menginjeksi context
    try:
        from django.test.utils import setup_test_environment, _TestState
        if not hasattr(_TestState, "saved_data"):
            setup_test_environment()
    except Exception:
        pass

    # 1. Cek Model & Field
    score_model = 0
    model_notes = []
    try:
        fields = [f.name for f in StudyLog._meta.get_fields()]
        expected_fields = ['id', 'subject', 'topic', 'notes', 'difficulty', 'created_at']
        missing = [f for f in expected_fields if f not in fields]
        if not missing:
            # Test instance
            test_obj = StudyLog(subject="PBP", topic="MVT", notes="Refleksi", difficulty=4)
            str_ok = (str(test_obj) == "PBP - MVT")
            prop_ok = (hasattr(test_obj, 'is_challenging') and test_obj.is_challenging is True)
            test_obj_easy = StudyLog(subject="PBP", topic="MVT", notes="Refleksi", difficulty=2)
            prop_easy_ok = (hasattr(test_obj_easy, 'is_challenging') and test_obj_easy.is_challenging is False)

            if str_ok and prop_ok and prop_easy_ok:
                score_model = 20
                model_notes.append("✅ Model StudyLog, fields, __str__, dan property is_challenging valid sempurna!")
            else:
                score_model = 10
                model_notes.append("⚠️ Field model lengkap, tapi __str__ atau property is_challenging belum sesuai spesifikasi.")
        else:
            model_notes.append(f"❌ Field belum lengkap. Field yang belum ada: {', '.join(missing)}")
    except Exception as e:
        model_notes.append(f"❌ Error saat memvalidasi model: {str(e)}")

    total_score += score_model
    results.append({
        'title': 'Bagian 1: Model StudyLog & Properti (20 Poin)',
        'score': score_model,
        'max_score': 20,
        'status': 'PASSED' if score_model == 20 else 'INCOMPLETE',
        'notes': model_notes,
    })

    # 2. Cek URLs & MVT Read (show_logs)
    score_read = 0
    read_notes = []
    try:
        from django.test import Client
        c = Client()
        resp = c.get('/')
        if resp.status_code == 200:
            context_ok = False
            if hasattr(resp, 'context') and resp.context is not None:
                context_ok = ('logs' in resp.context and 'form' in resp.context)
            else:
                html = resp.content.decode('utf-8', errors='ignore')
                context_ok = ('name="subject"' in html and 'name="topic"' in html and 'name="notes"' in html)

            if context_ok:
                score_read = 20
                read_notes.append("✅ View show_logs terhubung dengan baik ke template dan context memuat logs serta form.")
            else:
                score_read = 10
                read_notes.append("⚠️ Halaman terbuka 200 OK, tetapi variabel context 'logs' atau 'form' belum lengkap.")
        else:
            read_notes.append(f"❌ Route '/' mengembalikan status code {resp.status_code} alih-alih 200.")
    except Exception as e:
        read_notes.append(f"❌ Error saat mengakses root page: {str(e)}")

    total_score += score_read
    results.append({
        'title': 'Bagian 2: View show_logs & DTL Template (20 Poin)',
        'score': score_read,
        'max_score': 20,
        'status': 'PASSED' if score_read == 20 else 'INCOMPLETE',
        'notes': read_notes,
    })

    # 3. Cek Form & Create View
    score_create = 0
    create_notes = []
    try:
        from django.test import Client
        form_fields = list(StudyLogForm.Meta.fields) if hasattr(StudyLogForm, 'Meta') and hasattr(StudyLogForm.Meta, 'fields') else []
        expected_form_fields = ['subject', 'topic', 'notes', 'difficulty']
        form_fields_ok = all(f in form_fields for f in expected_form_fields)

        if form_fields_ok:
            c = Client()
            init_count = StudyLog.objects.count()
            post_resp = c.post('/create/', {
                'subject': 'SDA',
                'topic': 'Binary Search Tree',
                'notes': 'Memahami rekursi pada tree traversal',
                'difficulty': 4,
            })
            if post_resp.status_code in (302, 200) and StudyLog.objects.count() == init_count + 1:
                score_create = 20
                create_notes.append("✅ Form ModelForm valid dan view create_log berhasil menyimpan data baru ke database!")
            else:
                score_create = 10
                create_notes.append("⚠️ StudyLogForm sudah terdefinisi, namun view create_log belum berhasil menyimpan data melalui POST.")
        else:
            create_notes.append("❌ StudyLogForm belum memuat fields: subject, topic, notes, difficulty.")
    except Exception as e:
        create_notes.append(f"❌ Error saat memvalidasi form create: {str(e)}")

    total_score += score_create
    results.append({
        'title': 'Bagian 3: ModelForm & View create_log (20 Poin)',
        'score': score_create,
        'max_score': 20,
        'status': 'PASSED' if score_create == 20 else 'INCOMPLETE',
        'notes': create_notes,
    })

    # 4. Cek Delete & JSON Delivery
    score_del_json = 0
    del_json_notes = []
    try:
        from django.test import Client
        c = Client()
        # Test create item to delete
        item = StudyLog.objects.create(subject="Basdat", topic="SQL Join", notes="Inner vs Left Join", difficulty=3)
        item_id = item.id
        del_resp = c.get(f'/delete/{item_id}/')
        deleted_ok = not StudyLog.objects.filter(id=item_id).exists()

        # Test JSON
        json_resp = c.get('/json/')
        json_ok = (json_resp.status_code == 200 and 'application/json' in json_resp.get('Content-Type', ''))
        has_content = False
        try:
            parsed = json.loads(json_resp.content.decode('utf-8'))
            has_content = isinstance(parsed, list)
        except Exception:
            json_ok = False

        if deleted_ok and json_ok:
            score_del_json = 20
            del_json_notes.append("✅ View delete_log berhasil menghapus record dan endpoint /json/ mengembalikan JSON yang valid!")
        elif deleted_ok or json_ok:
            score_del_json = 10
            del_json_notes.append("⚠️ Salah satu dari delete_log atau endpoint /json/ berhasil, periksa bagian yang belum selesai.")
        else:
            del_json_notes.append("❌ View delete_log atau endpoint /json/ belum berjalan dengan benar.")
    except Exception as e:
        del_json_notes.append(f"❌ Error saat memvalidasi delete & JSON: {str(e)}")

    total_score += score_del_json
    results.append({
        'title': 'Bagian 4: View delete_log & JSON Delivery (20 Poin)',
        'score': score_del_json,
        'max_score': 20,
        'status': 'PASSED' if score_del_json == 20 else 'INCOMPLETE',
        'notes': del_json_notes,
    })

    # 5. Cek Unit Tests
    score_test = 0
    test_notes = []
    try:
        import unittest
        from io import StringIO
        from tracker.tests import StudyLogMVTTest
        suite = unittest.TestLoader().loadTestsFromTestCase(StudyLogMVTTest)
        stream = StringIO()
        res = unittest.TextTestRunner(stream=stream).run(suite)
        if res.wasSuccessful():
            score_test = 20
            test_notes.append("✅ Seluruh test suite pada tracker/tests.py lulus 100% tanpa error!")
        else:
            score_test = 5
            test_notes.append(f"⚠️ Masih ada unit test yang gagal ({len(res.failures)} failures, {len(res.errors)} errors). Jalankan `python manage.py test tracker` untuk memeriksa.")
    except Exception as e:
        test_notes.append(f"❌ Unit test belum dapat dijalankan dengan sukses: {str(e)}")

    total_score += score_test
    results.append({
        'title': 'Bagian 5: Unit Testing Passthrough (20 Poin)',
        'score': score_test,
        'max_score': 20,
        'status': 'PASSED' if score_test == 20 else 'INCOMPLETE',
        'notes': test_notes,
    })

    context = {
        'total_score': total_score,
        'is_perfect': (total_score == 100),
        'results': results,
    }
    return render(request, 'tracker/grade.html', context)
