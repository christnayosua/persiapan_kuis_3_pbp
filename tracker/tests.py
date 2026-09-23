from django.test import TestCase, Client
from django.urls import reverse
from tracker.models import StudyLog
import json


class StudyLogMVTTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.log1 = StudyLog.objects.create(
            subject="PBP",
            topic="Django MVT dan Routing",
            notes="Mempelajari pemisahan Model, View, Template serta penggunaan include urls.",
            difficulty=3
        )
        self.log2 = StudyLog.objects.create(
            subject="SDA",
            topic="Balanced Search Tree AVL",
            notes="Rotasi kiri dan kanan untuk menyeimbangkan tree.",
            difficulty=5
        )

    def test_root_url_is_accessible_and_uses_correct_template(self):
        """Memastikan URL root (show_logs) mengembalikan status 200 dan template tracker/index.html"""
        response = self.client.get(reverse('tracker:show_logs'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tracker/index.html')

    def test_model_str_representation(self):
        """Memastikan method __str__ mengembalikan format '{subject} - {topic}'"""
        self.assertEqual(str(self.log1), "PBP - Django MVT dan Routing")

    # ==========================================================================
    # TUGAS 5: Lengkapi Unit Test di Bawah Ini! (20 Poin)
    # ==========================================================================
    # Mahasiswa diminta melengkapi test_is_challenging_property untuk menguji:
    # 1. Objek log1 (difficulty=3) menghasilkan is_challenging == False
    # 2. Objek log2 (difficulty=5) menghasilkan is_challenging == True
    # ==========================================================================
    def test_is_challenging_property(self):
        # TODO: Tambahkan assertion untuk menguji property is_challenging pada log1 dan log2!
        # Petunjuk:
        # self.assertFalse(self.log1.is_challenging)
        # self.assertTrue(self.log2.is_challenging)
        pass  # TODO: Ganti pass ini dengan assertions yang benar

    def test_create_log_via_post(self):
        """Menguji penambahan data baru melalui form POST"""
        initial_count = StudyLog.objects.count()
        response = self.client.post(reverse('tracker:create_log'), {
            'subject': 'Basdat',
            'topic': 'Normalisasi Database 1NF-3NF',
            'notes': 'Menghilangkan anomali pembaruan dan redundansi data.',
            'difficulty': 4
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(StudyLog.objects.count(), initial_count + 1)
        newest = StudyLog.objects.latest('created_at')
        self.assertEqual(newest.subject, 'Basdat')

    def test_delete_log(self):
        """Menguji penghapusan data log"""
        to_delete_id = self.log1.id
        response = self.client.get(reverse('tracker:delete_log', args=[to_delete_id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(StudyLog.objects.filter(id=to_delete_id).exists())

    def test_json_endpoint(self):
        """Menguji data delivery dalam format JSON"""
        response = self.client.get(reverse('tracker:logs_json'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('application/json', response.get('Content-Type', ''))
        data = json.loads(response.content.decode('utf-8'))
        self.assertIsInstance(data, list)
        self.assertGreaterEqual(len(data), 2)
