import uuid
import json
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.core import serializers
from django.db.models import Q
from tracker.models import StudyLog
from tracker.forms import StudyLogForm


# ==============================================================================
# TUGAS 2 (Bagian B): View show_logs dengan Dukungan Filter Pencarian
# ==============================================================================
def show_logs(request):
    """
    Menampilkan daftar catatan sesi belajar dengan fitur pencarian (search/filter)
    berdasarkan subject atau topic melalui query parameter GET (?search=).
    """
    search_query = request.GET.get('search', '').strip() or request.GET.get('q', '').strip()
    
    if search_query:
        logs = StudyLog.objects.filter(
            Q(subject__icontains=search_query) | Q(topic__icontains=search_query)
        ).order_by('-created_at')
    else:
        logs = StudyLog.objects.all().order_by('-created_at')

    form = StudyLogForm()

    context = {
        'logs': logs,
        'form': form,
        'search_query': search_query,
    }
    return render(request, 'tracker/index.html', context)


# ==============================================================================
# TUGAS 3 (Bagian A): View create_log (Create via ModelForm)
# ==============================================================================
def create_log(request):
    """
    Membuat catatan belajar baru melalui form ModelForm via POST.
    """
    if request.method == 'POST':
        form = StudyLogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tracker:show_logs')

    return redirect('tracker:show_logs')


# ==============================================================================
# TUGAS 3 (Bagian B): View edit_log (Update via ModelForm Instance)
# ==============================================================================
def edit_log(request, log_id):
    """
    Mengubah data catatan belajar yang sudah ada menggunakan form ber-instance.
    """
    log = get_object_or_404(StudyLog, pk=log_id)
    form = StudyLogForm(request.POST or None, instance=log)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('tracker:show_logs')

    context = {
        'form': form,
        'log': log,
    }
    return render(request, 'tracker/edit_log.html', context)


# ==============================================================================
# TUGAS 4 (Bagian A): View upvote_log (Action Mutasi Model)
# ==============================================================================
def upvote_log(request, log_id):
    """
    Menambah 1 nilai upvote/apresiasi pada catatan belajar terpilih via POST.
    """
    log = get_object_or_404(StudyLog, pk=log_id)
    if request.method == 'POST':
        log.increment_upvotes()
    return redirect('tracker:show_logs')


# ==============================================================================
# TUGAS 4 (Bagian B): View delete_log (Delete Data)
# ==============================================================================
def delete_log(request, log_id):
    """
    Menghapus catatan belajar berdasarkan UUID primary key.
    Mendukung POST dan GET demi kenyamanan pengujian & antarmuka web.
    """
    log = get_object_or_404(StudyLog, pk=log_id)
    log.delete()
    return redirect('tracker:show_logs')


# ==============================================================================
# TUGAS 4 (Bagian C): View logs_json (Data Delivery JSON)
# ==============================================================================
def logs_json(request):
    """
    Mengembalikan seluruh data StudyLog dalam format JSON.
    """
    data = StudyLog.objects.all()
    return HttpResponse(
        serializers.serialize('json', data),
        content_type="application/json"
    )


# ==============================================================================
# AUTO-GRADER ENGINE (UI Penilaian Grade 100)
# ==============================================================================
def grade_view(request):
    results = []
    total_score = 0

    try:
        from django.test.utils import setup_test_environment, _TestState
        if not hasattr(_TestState, "saved_data"):
            setup_test_environment()
    except Exception:
        pass

    # 1. Cek Model, UUID, & increment_upvotes (20 Poin)
    score_model = 0
    model_notes = []
    try:
        fields = [f.name for f in StudyLog._meta.get_fields()]
        expected_fields = ['id', 'subject', 'topic', 'notes', 'reference_url', 'difficulty', 'upvotes', 'created_at']
        missing = [f for f in expected_fields if f not in fields]
        if not missing:
            test_obj = StudyLog(
                subject="PBP",
                topic="MVT",
                notes="Refleksi",
                reference_url="https://docs.djangoproject.com/",
                difficulty=4
            )
            uuid_ok = isinstance(test_obj.id, uuid.UUID)
            str_ok = (str(test_obj) == "PBP - MVT")
            prop_hard_ok = (hasattr(test_obj, 'is_challenging') and test_obj.is_challenging is True)
            
            test_obj_easy = StudyLog(subject="PBP", topic="MVT", notes="Refleksi", difficulty=2)
            prop_easy_ok = (hasattr(test_obj_easy, 'is_challenging') and test_obj_easy.is_challenging is False)

            # Cek method mutasi increment_upvotes
            test_obj.save()
            init_votes = test_obj.upvotes
            test_obj.increment_upvotes()
            test_obj.refresh_from_db()
            mutasi_ok = (test_obj.upvotes == init_votes + 1)
            test_obj.delete()

            if uuid_ok and str_ok and prop_hard_ok and prop_easy_ok and mutasi_ok:
                score_model = 20
                model_notes.append("✅ Model StudyLog, UUIDv4 Primary Key, URLField, is_challenging, dan method increment_upvotes valid sempurna!")
            else:
                score_model = 10
                model_notes.append("⚠️ Field ada, tetapi UUID, __str__, property is_challenging, atau increment_upvotes belum sesuai.")
        else:
            model_notes.append(f"❌ Field belum lengkap. Field yang belum ada: {', '.join(missing)}")
    except Exception as e:
        model_notes.append(f"❌ Error saat memvalidasi model: {str(e)}")

    total_score += score_model
    results.append({
        'title': 'Bagian 1: Model StudyLog, UUIDv4 & Method Mutasi (20 Poin)',
        'score': score_model,
        'max_score': 20,
        'status': 'PASSED' if score_model == 20 else 'INCOMPLETE',
        'notes': model_notes,
    })

    # 2. Cek URLs & MVT Read + Search Filter (20 Poin)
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
                context_ok = ('name="subject"' in html and 'name="topic"' in html)

            # Uji fungsionalitas search filter
            item1 = StudyLog.objects.create(subject="PBP-SearchCheck", topic="Django MVT", notes="A", difficulty=3)
            item2 = StudyLog.objects.create(subject="SDA-SearchCheck", topic="AVL Tree", notes="B", difficulty=5)
            
            search_resp = c.get('/?search=PBP-SearchCheck')
            search_ok = False
            if search_resp.status_code == 200 and hasattr(search_resp, 'context') and search_resp.context is not None:
                returned_ids = [str(x.id) for x in search_resp.context['logs']]
                search_ok = (str(item1.id) in returned_ids and str(item2.id) not in returned_ids)
            elif search_resp.status_code == 200:
                html = search_resp.content.decode('utf-8', errors='ignore')
                search_ok = ('PBP-SearchCheck' in html and 'SDA-SearchCheck' not in html)

            item1.delete()
            item2.delete()

            if context_ok and search_ok:
                score_read = 20
                read_notes.append("✅ View show_logs terhubung ke template, context lengkap, dan fitur pencarian (?search=) berjalan akurat!")
            elif context_ok:
                score_read = 12
                read_notes.append("⚠️ Halaman show_logs aktif, tetapi logika penyaringan query pencarian belum memfilter hasil.")
            else:
                score_read = 8
                read_notes.append("⚠️ Halaman 200 OK, tetapi context 'logs' atau 'form' belum dioper ke template.")
        else:
            read_notes.append(f"❌ Route '/' mengembalikan status code {resp.status_code} alih-alih 200.")
    except Exception as e:
        read_notes.append(f"❌ Error saat mengakses root page: {str(e)}")

    total_score += score_read
    results.append({
        'title': 'Bagian 2: View show_logs & Filter Pencarian (20 Poin)',
        'score': score_read,
        'max_score': 20,
        'status': 'PASSED' if score_read == 20 else 'INCOMPLETE',
        'notes': read_notes,
    })

    # 3. Cek ModelForm, create_log, & edit_log (20 Poin)
    score_form = 0
    form_notes = []
    try:
        from django.test import Client
        form_fields = list(StudyLogForm.Meta.fields) if hasattr(StudyLogForm, 'Meta') and hasattr(StudyLogForm.Meta, 'fields') else []
        expected_form_fields = ['subject', 'topic', 'notes', 'reference_url', 'difficulty']
        form_fields_ok = all(f in form_fields for f in expected_form_fields)

        if form_fields_ok:
            c = Client()
            init_count = StudyLog.objects.count()
            post_resp = c.post('/create/', {
                'subject': 'Basdat',
                'topic': 'ERD & Normalization',
                'notes': 'Memahami 1NF, 2NF, 3NF',
                'reference_url': 'https://www.postgresql.org/docs/',
                'difficulty': 4,
            })
            create_ok = (post_resp.status_code in (302, 200) and StudyLog.objects.count() == init_count + 1)
            
            created_item = StudyLog.objects.latest('created_at')
            edit_resp = c.post(f'/edit/{created_item.id}/', {
                'subject': 'Basdat Revisi',
                'topic': 'ERD, Relasi & BCNF',
                'notes': 'Catatan diperbarui setelah latihan.',
                'reference_url': 'https://www.postgresql.org/docs/',
                'difficulty': 5,
            })
            created_item.refresh_from_db()
            edit_ok = (edit_resp.status_code in (302, 200) and created_item.subject == 'Basdat Revisi' and created_item.difficulty == 5)
            created_item.delete()

            if create_ok and edit_ok:
                score_form = 20
                form_notes.append("✅ ModelForm valid, serta view create_log dan edit_log berhasil menyimpan/mengupdate data!")
            elif create_ok:
                score_form = 12
                form_notes.append("⚠️ create_log berhasil, tetapi edit_log belum berhasil memperbarui data di database.")
            else:
                score_form = 8
                form_notes.append("⚠️ Form terdefinisi, namun penyimpanan via create_log belum berhasil.")
        else:
            form_notes.append(f"❌ StudyLogForm belum memuat seluruh fields: {', '.join(expected_form_fields)}.")
    except Exception as e:
        form_notes.append(f"❌ Error saat memvalidasi form create & edit: {str(e)}")

    total_score += score_form
    results.append({
        'title': 'Bagian 3: ModelForm, View create_log & edit_log (20 Poin)',
        'score': score_form,
        'max_score': 20,
        'status': 'PASSED' if score_form == 20 else 'INCOMPLETE',
        'notes': form_notes,
    })

    # 4. Cek Upvote, Delete, & JSON Delivery (20 Poin)
    score_del_act = 0
    del_act_notes = []
    try:
        from django.test import Client
        c = Client()
        item = StudyLog.objects.create(subject="SDA", topic="Graph BFS", notes="Queue traversal", difficulty=3, upvotes=0)
        item_id = item.id

        # Uji upvote
        up_resp = c.post(f'/upvote/{item_id}/')
        item.refresh_from_db()
        upvote_ok = (up_resp.status_code in (302, 200) and item.upvotes == 1)

        # Uji delete
        del_resp = c.get(f'/delete/{item_id}/')
        deleted_ok = not StudyLog.objects.filter(id=item_id).exists()

        # Uji JSON
        json_resp = c.get('/json/')
        json_ok = (json_resp.status_code == 200 and 'application/json' in json_resp.get('Content-Type', ''))

        if upvote_ok and deleted_ok and json_ok:
            score_del_act = 20
            del_act_notes.append("✅ View upvote_log berhasil menaikkan counter, delete_log berhasil menghapus, dan endpoint /json/ valid!")
        elif deleted_ok and json_ok:
            score_del_act = 14
            del_act_notes.append("⚠️ Delete dan JSON berfungsi, namun upvote_log via POST belum berhasil menaikkan counter upvotes.")
        else:
            score_del_act = 8
            del_act_notes.append("⚠️ Periksa kembali penanganan view upvote_log, delete_log, atau format serialisasi JSON.")
    except Exception as e:
        del_act_notes.append(f"❌ Error saat memvalidasi action upvote, delete & JSON: {str(e)}")

    total_score += score_del_act
    results.append({
        'title': 'Bagian 4: Action upvote_log, delete_log & JSON (20 Poin)',
        'score': score_del_act,
        'max_score': 20,
        'status': 'PASSED' if score_del_act == 20 else 'INCOMPLETE',
        'notes': del_act_notes,
    })

    # 5. Cek Unit Tests (20 Poin)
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
            test_notes.append(f"✅ Seluruh unit test suite ({res.testsRun} tests) pada tracker/tests.py lulus 100% tanpa error!")
        else:
            score_test = 5
            test_notes.append(f"⚠️ Masih ada unit test yang gagal ({len(res.failures)} failures, {len(res.errors)} errors).")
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
