import uuid
import json
from django.test import TestCase, Client
from django.urls import reverse
from tracker.models import StudyLog


class StudyLogMVTTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.log1 = StudyLog.objects.create(
            subject="PBP",
            topic="Django MVT dan Routing",
            notes="Mempelajari pemisahan Model, View, Template serta penggunaan include urls.",
            reference_url="https://docs.djangoproject.com/en/5.0/topics/http/urls/",
            difficulty=3,
            upvotes=0
        )
        self.log2 = StudyLog.objects.create(
            subject="SDA",
            topic="Balanced Search Tree AVL",
            notes="Rotasi kiri dan kanan untuk menyeimbangkan tree.",
            reference_url="https://en.wikipedia.org/wiki/AVL_tree",
            difficulty=5,
            upvotes=2
        )

    def test_uuid_primary_key(self):
        """Memastikan id objek bertipe UUIDv4 dan bukan auto-increment integer"""
        self.assertIsInstance(self.log1.id, uuid.UUID)
        self.assertIsInstance(self.log2.id, uuid.UUID)
        self.assertNotEqual(str(self.log1.id), str(self.log2.id))

    def test_root_url_is_accessible_and_uses_correct_template(self):
        """Memastikan URL root (show_logs) mengembalikan status 200 dan template tracker/index.html"""
        response = self.client.get(reverse('tracker:show_logs'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tracker/index.html')
        self.assertIn('logs', response.context)
        self.assertIn('form', response.context)

    def test_model_str_representation(self):
        """Memastikan method __str__ mengembalikan format '{subject} - {topic}'"""
        self.assertEqual(str(self.log1), "PBP - Django MVT dan Routing")

    def test_is_challenging_property(self):
        """Memastikan property is_challenging mengembalikan True jika difficulty >= 4"""
        self.assertFalse(self.log1.is_challenging)
        self.assertTrue(self.log2.is_challenging)

    def test_increment_upvotes_method(self):
        """Menguji method increment_upvotes untuk menambah counter apresiasi pada model"""
        initial_votes = self.log1.upvotes
        self.log1.increment_upvotes()
        self.log1.refresh_from_db()
        self.assertEqual(self.log1.upvotes, initial_votes + 1)
        self.log1.increment_upvotes()
        self.log1.refresh_from_db()
        self.assertEqual(self.log1.upvotes, initial_votes + 2)

    def test_search_filter(self):
        """Menguji fitur pencarian log berdasarkan subject atau topic via query parameter GET"""
        response_pbp = self.client.get(reverse('tracker:show_logs') + '?search=PBP')
        self.assertEqual(response_pbp.status_code, 200)
        pbp_ids = [log.id for log in response_pbp.context['logs']]
        self.assertIn(self.log1.id, pbp_ids)
        self.assertNotIn(self.log2.id, pbp_ids)

        response_tree = self.client.get(reverse('tracker:show_logs') + '?search=AVL')
        self.assertEqual(response_tree.status_code, 200)
        tree_ids = [log.id for log in response_tree.context['logs']]
        self.assertIn(self.log2.id, tree_ids)
        self.assertNotIn(self.log1.id, tree_ids)

    def test_create_log_via_post(self):
        """Menguji penambahan data baru melalui form POST"""
        initial_count = StudyLog.objects.count()
        response = self.client.post(reverse('tracker:create_log'), {
            'subject': 'Basdat',
            'topic': 'Normalisasi Database 1NF-3NF',
            'notes': 'Menghilangkan anomali pembaruan dan redundansi data.',
            'reference_url': 'https://www.postgresql.org/docs/',
            'difficulty': 4
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(StudyLog.objects.count(), initial_count + 1)
        newest = StudyLog.objects.latest('created_at')
        self.assertEqual(newest.subject, 'Basdat')
        self.assertEqual(newest.reference_url, 'https://www.postgresql.org/docs/')

    def test_edit_log_via_post(self):
        """Menguji pembaruan data yang sudah ada via form edit POST"""
        target_id = self.log1.id
        response = self.client.post(reverse('tracker:edit_log', args=[target_id]), {
            'subject': 'PBP Terupdate',
            'topic': 'Django MVT, Forms & View Logic',
            'notes': 'Pemahaman MVT semakin matang setelah latihan.',
            'reference_url': 'https://docs.djangoproject.com/',
            'difficulty': 5
        })
        self.assertEqual(response.status_code, 302)
        self.log1.refresh_from_db()
        self.assertEqual(self.log1.subject, 'PBP Terupdate')
        self.assertEqual(self.log1.difficulty, 5)

    def test_upvote_action_via_post(self):
        """Menguji pemanggilan action upvote_log via POST"""
        target_id = self.log1.id
        initial_votes = self.log1.upvotes
        response = self.client.post(reverse('tracker:upvote_log', args=[target_id]))
        self.assertEqual(response.status_code, 302)
        self.log1.refresh_from_db()
        self.assertEqual(self.log1.upvotes, initial_votes + 1)

    def test_delete_log(self):
        """Menguji penghapusan data log menggunakan UUID"""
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
