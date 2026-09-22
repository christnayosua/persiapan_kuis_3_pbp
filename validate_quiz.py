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
    # 1. VALIDASI MODEL & PROPERTY (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[1/5] 📦 Memeriksa tracker/models.py (Model StudyLog & Properti)...")
    score_1 = 0
    try:
        fields = [f.name for f in StudyLog._meta.get_fields()]
        expected = ['id', 'subject', 'topic', 'notes', 'difficulty', 'created_at']
        missing = [f for f in expected if f not in fields]

        if missing:
            print(f"   ❌ Field model belum lengkap! Kurang: {', '.join(missing)}")
        else:
            test_hard = StudyLog(subject="PBP", topic="MVT", notes="Refleksi", difficulty=5)
            test_easy = StudyLog(subject="PBP", topic="MVT", notes="Refleksi", difficulty=2)
            
            str_ok = (str(test_hard) == "PBP - MVT")
            prop_hard_ok = (hasattr(test_hard, 'is_challenging') and test_hard.is_challenging is True)
            prop_easy_ok = (hasattr(test_easy, 'is_challenging') and test_easy.is_challenging is False)

            if str_ok and prop_hard_ok and prop_easy_ok:
                score_1 = 20
                print("   ✅ Model StudyLog, __str__, dan property is_challenging valid! (20/20)")
            else:
                score_1 = 10
                print("   ⚠️ Field ada, tetapi __str__ ('PBP - MVT') atau property is_challenging belum benar. (10/20)")
    except Exception as e:
        print(f"   ❌ Error saat memeriksa model: {e}")

    total_score += score_1

    # --------------------------------------------------------------------------
    # 2. VALIDASI URLS & MVT READ VIEW (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[2/5] 🌐 Memeriksa Routing URLs & View show_logs...")
    score_2 = 0
    try:
        resp = client.get('/')
        if resp.status_code == 200:
            if 'logs' in resp.context and 'form' in resp.context:
                score_2 = 20
                print("   ✅ Route '/' aktif (200 OK) dan context 'logs' serta 'form' tersedia! (20/20)")
            else:
                score_2 = 10
                print("   ⚠️ Halaman root 200 OK, tetapi variabel context 'logs' atau 'form' belum dioper ke template. (10/20)")
        else:
            print(f"   ❌ Root URL ('/') mengembalikan status code {resp.status_code} alih-alih 200.")
    except Exception as e:
        print(f"   ❌ Error saat membuka halaman utama: {e}")

    total_score += score_2

    # --------------------------------------------------------------------------
    # 3. VALIDASI MODELFORM & VIEW CREATE (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[3/5] 📝 Memeriksa tracker/forms.py & View create_log...")
    score_3 = 0
    try:
        form_fields = list(StudyLogForm.Meta.fields) if hasattr(StudyLogForm, 'Meta') and hasattr(StudyLogForm.Meta, 'fields') else []
        expected_fields = ['subject', 'topic', 'notes', 'difficulty']
        fields_match = all(f in form_fields for f in expected_fields)

        if not fields_match:
            print("   ❌ StudyLogForm belum memuat fields: subject, topic, notes, difficulty.")
        else:
            init_count = StudyLog.objects.count()
            post_data = {
                'subject': 'SDA',
                'topic': 'Graph BFS/DFS',
                'notes': 'Antrian untuk BFS, Rekursi/Stack untuk DFS.',
                'difficulty': 4,
            }
            post_resp = client.post('/create/', post_data)
            if post_resp.status_code in (302, 200) and StudyLog.objects.count() == init_count + 1:
                score_3 = 20
                print("   ✅ ModelForm valid dan view create_log berhasil menyimpan data baru! (20/20)")
            else:
                score_3 = 10
                print("   ⚠️ Form terdefinisi, tetapi POST ke '/create/' belum berhasil menyimpan data. (10/20)")
    except Exception as e:
        print(f"   ❌ Error saat memeriksa create_log: {e}")

    total_score += score_3

    # --------------------------------------------------------------------------
    # 4. VALIDASI VIEW DELETE & JSON ENDPOINT (20 POIN)
    # --------------------------------------------------------------------------
    print("\n[4/5] ⚡ Memeriksa View delete_log & Endpoint JSON...")
    score_4 = 0
    try:
        test_item = StudyLog.objects.create(subject="Basdat", topic="DDL & DML", notes="Create, Alter, Drop", difficulty=2)
        target_id = test_item.id
        client.get(f'/delete/{target_id}/')
        del_success = not StudyLog.objects.filter(id=target_id).exists()

        json_resp = client.get('/json/')
        json_success = False
        if json_resp.status_code == 200 and 'application/json' in json_resp.get('Content-Type', ''):
            try:
                data = json.loads(json_resp.content.decode('utf-8'))
                if isinstance(data, list):
                    json_success = True
            except Exception:
                pass

        if del_success and json_success:
            score_4 = 20
            print("   ✅ View delete_log berhasil menghapus data & endpoint /json/ valid! (20/20)")
        elif del_success or json_success:
            score_4 = 10
            print("   ⚠️ Salah satu dari delete_log atau /json/ sudah benar, periksa bagian yang lain. (10/20)")
        else:
            print("   ❌ Fitur delete_log dan endpoint /json/ belum berjalan dengan benar.")
    except Exception as e:
        print(f"   ❌ Error saat memeriksa delete & JSON: {e}")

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
            print("   ✅ Seluruh unit test pada tracker/tests.py lulus 100%! (20/20)")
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
        print("Silakan tinjau petunjuk di SOAL_KUIS.md dan lengkapi bagian bertanda '# TODO'.")
        print("Kamu juga bisa membuka http://127.0.0.1:8000/grade/ di browser untuk panduan interaktif!\n")


if __name__ == '__main__':
    run_validator()
