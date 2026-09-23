#!/usr/bin/env python
"""
================================================================================
🎯 VALIDATOR AUTO-GRADER: Programming Quiz PBP (Tutorial 1 - 3)
================================================================================
Jalankan skrip ini kapan saja untuk mengecek apakah implementasi kuis kamu
sudah memenuhi seluruh kriteria atau belum:

    python validate_quiz.py

Jika seluruh komponen sukses (Grade 100/100), kamu akan mendapatkan badge
kelulusan sempurna baik di terminal maupun di antarmuka web:
http://127.0.0.1:8000/grade/
================================================================================
"""

import os
import sys
import uuid
import json
from io import StringIO

if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'studylog_project.settings')

try:
    import django
    django.setup()
except Exception as e:
    print(f"\n❌ Gagal menginisialisasi Django: {e}")
    print("Pastikan kamu sudah mengaktifkan virtual environment terlebih dahulu!\n")
    sys.exit(1)

from django.test import Client
from django.test.utils import setup_test_environment
from tracker.models import StudyLog
from tracker.forms import StudyLogForm
from tracker.tests import StudyLogMVTTest
import unittest

setup_test_environment()


def run_validator():
    print("\n" + "=" * 70)
    print("      🦉 BURHAN STUDYLOG AUTO-GRADER (PBP TUTORIAL 1 - 3) 🦉      ")
    print("=" * 70)

    total_score = 0
    client = Client()

    # --------------------------------------------------------------------------
    # 1. VALIDASI MODEL, UUIDv4, URLField & METHOD MUTASI (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[1/5] 📦 Memeriksa tracker/models.py (Model, UUIDv4, & Method Mutasi)...")
    score_1 = 0
    try:
        fields = [f.name for f in StudyLog._meta.get_fields()]
        expected = ['id', 'subject', 'topic', 'notes', 'reference_url', 'difficulty', 'upvotes', 'created_at']
        missing = [f for f in expected if f not in fields]

        if missing:
            print(f"   ❌ Field model belum lengkap! Kurang: {', '.join(missing)}")
        else:
            test_hard = StudyLog(
                subject="PBP",
                topic="MVT",
                notes="Refleksi",
                reference_url="https://docs.djangoproject.com/",
                difficulty=5
            )
            test_easy = StudyLog(
                subject="PBP",
                topic="MVT",
                notes="Refleksi",
                difficulty=2
            )
            
            uuid_ok = isinstance(test_hard.id, uuid.UUID)
            str_ok = (str(test_hard) == "PBP - MVT")
            prop_hard_ok = (hasattr(test_hard, 'is_challenging') and test_hard.is_challenging is True)
            prop_easy_ok = (hasattr(test_easy, 'is_challenging') and test_easy.is_challenging is False)

            # Cek method increment_upvotes
            test_hard.save()
            init_v = test_hard.upvotes
            test_hard.increment_upvotes()
            test_hard.refresh_from_db()
            mutasi_ok = (test_hard.upvotes == init_v + 1)
            test_hard.delete()

            if uuid_ok and str_ok and prop_hard_ok and prop_easy_ok and mutasi_ok:
                score_1 = 20
                print("   ✅ Model StudyLog, UUIDv4, URLField, is_challenging, & increment_upvotes valid! (20/20)")
            else:
                score_1 = 10
                print("   ⚠️ Field ada, tetapi UUIDv4, __str__, property is_challenging, atau increment_upvotes belum benar. (10/20)")
    except Exception as e:
        print(f"   ❌ Error saat memeriksa model: {e}")

    total_score += score_1

    # --------------------------------------------------------------------------
    # 2. VALIDASI ROUTING URLS, VIEW show_logs & SEARCH FILTER (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[2/5] 🌐 Memeriksa Routing URLs, View show_logs & Filter Pencarian...")
    score_2 = 0
    try:
        resp = client.get('/')
        if resp.status_code == 200:
            context_ok = ('logs' in resp.context and 'form' in resp.context)
            
            # Buat sample untuk menguji pencarian
            item1 = StudyLog.objects.create(subject="PBP-AutoTest", topic="Django MVT", notes="A", difficulty=3)
            item2 = StudyLog.objects.create(subject="SDA-AutoTest", topic="AVL Tree", notes="B", difficulty=5)

            search_resp = client.get('/?search=PBP-AutoTest')
            search_ok = False
            if search_resp.status_code == 200 and 'logs' in search_resp.context:
                ids = [str(x.id) for x in search_resp.context['logs']]
                search_ok = (str(item1.id) in ids and str(item2.id) not in ids)

            item1.delete()
            item2.delete()

            if context_ok and search_ok:
                score_2 = 20
                print("   ✅ Route '/' aktif (200 OK), context lengkap, dan search filter (?search=) bekerja! (20/20)")
            elif context_ok:
                score_2 = 12
                print("   ⚠️ Route '/' aktif dan context lengkap, namun filter pencarian (?search=) belum memfilter query. (12/20)")
            else:
                score_2 = 8
                print("   ⚠️ Halaman root 200 OK, tetapi variabel context 'logs' atau 'form' belum dioper ke template. (8/20)")
        else:
            print(f"   ❌ Root URL ('/') mengembalikan status code {resp.status_code} alih-alih 200.")
    except Exception as e:
        print(f"   ❌ Error saat membuka halaman utama: {e}")

    total_score += score_2

    # --------------------------------------------------------------------------
    # 3. VALIDASI MODELFORM, VIEW create_log & VIEW edit_log (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[3/5] 📝 Memeriksa tracker/forms.py, View create_log & edit_log...")
    score_3 = 0
    try:
        form_fields = list(StudyLogForm.Meta.fields) if hasattr(StudyLogForm, 'Meta') and hasattr(StudyLogForm.Meta, 'fields') else []
        expected_fields = ['subject', 'topic', 'notes', 'reference_url', 'difficulty']
        fields_match = all(f in form_fields for f in expected_fields)

        if not fields_match:
            print(f"   ❌ StudyLogForm belum memuat seluruh fields: {', '.join(expected_fields)}.")
        else:
            init_count = StudyLog.objects.count()
            post_data = {
                'subject': 'SDA',
                'topic': 'Graph BFS/DFS',
                'notes': 'Antrian untuk BFS, Rekursi/Stack untuk DFS.',
                'reference_url': 'https://en.wikipedia.org/wiki/Breadth-first_search',
                'difficulty': 4,
            }
            post_resp = client.post('/create/', post_data)
            create_ok = (post_resp.status_code in (302, 200) and StudyLog.objects.count() == init_count + 1)
            
            latest_item = StudyLog.objects.latest('created_at')
            edit_data = {
                'subject': 'SDA Terupdate',
                'topic': 'Graph BFS/DFS & Dijkstra',
                'notes': 'Catatan telah diperbarui.',
                'reference_url': 'https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm',
                'difficulty': 5,
            }
            edit_resp = client.post(f'/edit/{latest_item.id}/', edit_data)
            latest_item.refresh_from_db()
            edit_ok = (edit_resp.status_code in (302, 200) and latest_item.subject == 'SDA Terupdate' and latest_item.difficulty == 5)
            latest_item.delete()

            if create_ok and edit_ok:
                score_3 = 20
                print("   ✅ ModelForm valid serta view create_log dan edit_log berhasil menyimpan & memperbarui data! (20/20)")
            elif create_ok:
                score_3 = 12
                print("   ⚠️ create_log berhasil, namun view edit_log belum berhasil memperbarui data di database. (12/20)")
            else:
                score_3 = 8
                print("   ⚠️ Form terdefinisi, tetapi POST ke '/create/' belum berhasil menyimpan data. (8/20)")
    except Exception as e:
        print(f"   ❌ Error saat memeriksa create_log atau edit_log: {e}")

    total_score += score_3

    # --------------------------------------------------------------------------
    # 4. VALIDASI ACTION upvote_log, delete_log & ENDPOINT JSON (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[4/5] ⚡ Memeriksa View upvote_log, delete_log & Endpoint JSON...")
    score_4 = 0
    try:
        test_item = StudyLog.objects.create(
            subject="Basdat",
            topic="DDL & DML",
            notes="Create, Alter, Drop",
            difficulty=2,
            upvotes=0
        )
        target_id = test_item.id

        # Uji upvote
        up_resp = client.post(f'/upvote/{target_id}/')
        test_item.refresh_from_db()
        up_success = (up_resp.status_code in (302, 200) and test_item.upvotes == 1)

        # Uji delete
        client.get(f'/delete/{target_id}/')
        del_success = not StudyLog.objects.filter(id=target_id).exists()

        # Uji json
        json_resp = client.get('/json/')
        json_success = False
        if json_resp.status_code == 200 and 'application/json' in json_resp.get('Content-Type', ''):
            try:
                data = json.loads(json_resp.content.decode('utf-8'))
                if isinstance(data, list):
                    json_success = True
            except Exception:
                pass

        if up_success and del_success and json_success:
            score_4 = 20
            print("   ✅ View upvote_log, delete_log, dan endpoint /json/ berfungsi sempurna! (20/20)")
        elif del_success and json_success:
            score_4 = 14
            print("   ⚠️ delete_log dan /json/ valid, tetapi action upvote_log via POST belum berhasil. (14/20)")
        else:
            score_4 = 8
            print("   ⚠️ Periksa kembali logika upvote_log, delete_log, atau /json/.")
    except Exception as e:
        print(f"   ❌ Error saat memeriksa upvote, delete & JSON: {e}")

    total_score += score_4

    # --------------------------------------------------------------------------
    # 5. VALIDASI UNIT TEST SUITE (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[5/5] 🧪 Menjalankan Django Unit Test Suite (tracker/tests.py)...")
    score_5 = 0
    try:
        suite = unittest.TestLoader().loadTestsFromTestCase(StudyLogMVTTest)
        stream = StringIO()
        res = unittest.TextTestRunner(stream=stream).run(suite)
        if res.wasSuccessful():
            score_5 = 20
            print(f"   ✅ Seluruh unit test ({res.testsRun} tests) pada tracker/tests.py lulus 100%! (20/20)")
        else:
            score_5 = 5
            print(f"   ⚠️ Masih ada unit test yang gagal ({len(res.failures)} failures, {len(res.errors)} errors). (5/20)")
    except Exception as e:
        print(f"   ❌ Unit test belum dapat dieksekusi dengan sukses: {e}")

    total_score += score_5

    # --------------------------------------------------------------------------
    # REKAPITULASI AKHIR & GRADE 100 BANNER
    # --------------------------------------------------------------------------
    print("\n" + "=" * 70)
    print(f"                SKOR AKHIR KAMU: {total_score} / 100 Poin                ")
    print("=" * 70)

    if total_score == 100:
        print(r"""
   _________________________________________________________
  |                                                         |
  |   🌟 🏆 SELAMAT! NILAI KAMU ADALAH GRADE 100! 🏆 🌟    |
  |                                                         |
  |   Semua spesifikasi Tutorial 01 sampai 03 berhasil      |
  |   kamu implementasikan secara sempurna tanpa cacat!     |
  |                                                         |
  |   Buka browser di:                                      |
  |   👉 http://127.0.0.1:8000/grade/                       |
  |   untuk melihat trofi emas dan sertifikat kelulusan!   |
  |_________________________________________________________|
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
        """)
    else:
        print(f"\n💡 Nilai kamu saat ini: {total_score}/100.")
        print("Silakan tinjau petunjuk di README.md dan lengkapi kriteria yang belum selesai.")
        print("Kamu juga bisa membuka http://127.0.0.1:8000/grade/ di browser untuk panduan interaktif!\n")


if __name__ == '__main__':
    run_validator()
