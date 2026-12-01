from datetime import date

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from events.models import CampusEvent


class CampusEventAPITest(APITestCase):
    def setUp(self) -> None:
        self.owner = User.objects.create_user(username="burhan", password="password123")
        self.other_user = User.objects.create_user(username="dina", password="password456")

        self.event1 = CampusEvent.objects.create(
            title="Workshop Flutter State",
            organizer="RISTEK UI",
            category="workshop",
            location="Lab 1102",
            event_date=date(2026, 12, 10),
            capacity=60,
            description="Belajar state management dengan Provider dan ChangeNotifier.",
            registration_url="https://ristek.cs.ui.ac.id/",
            is_featured=True,
            owner=self.owner,
        )
        self.event2 = CampusEvent.objects.create(
            title="Seminar Keamanan Web",
            organizer="CSC Fasilkom UI",
            category="seminar",
            location="Auditorium B",
            event_date=date(2026, 12, 12),
            capacity=100,
            description="Mengenal mitigasi XSS, CSRF, dan manajemen token API.",
            registration_url=None,
            is_featured=False,
            owner=self.other_user,
        )

    def test_public_can_list_and_filter_events(self) -> None:
        url = reverse("events:event_list_create")
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resp.data), 2)

        search_resp = self.client.get(url, {"search": "Flutter"})
        self.assertEqual(search_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(search_resp.data), 1)
        self.assertEqual(search_resp.data[0]["title"], "Workshop Flutter State")

        cat_resp = self.client.get(url, {"category": "seminar"})
        self.assertEqual(cat_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(cat_resp.data), 1)
        self.assertEqual(cat_resp.data[0]["category"], "seminar")

    def test_token_authentication_and_me_endpoint(self) -> None:
        token_url = reverse("events:login_token")
        bad_resp = self.client.post(token_url, {"username": "burhan", "password": "wrong"}, format="json")
        self.assertEqual(bad_resp.status_code, status.HTTP_400_BAD_REQUEST)

        ok_resp = self.client.post(token_url, {"username": "burhan", "password": "password123"}, format="json")
        self.assertEqual(ok_resp.status_code, status.HTTP_200_OK)
        self.assertIn("token", ok_resp.data)
        self.assertEqual(ok_resp.data["username"], "burhan")

        self.client.credentials(HTTP_AUTHORIZATION=f"Token {ok_resp.data['token']}")
        me_resp = self.client.get(reverse("events:current_user"))
        self.assertEqual(me_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(me_resp.data["username"], "burhan")

    def test_create_event_requires_auth_and_sanitizes_html(self) -> None:
        url = reverse("events:event_list_create")
        payload = {
            "title": "<b>Asistensi</b> PBP",
            "organizer": "Asdos PBP",
            "category": "asistensi",
            "location": "Lab 1104",
            "event_date": "2026-12-15",
            "capacity": 45,
            "description": "<script>alert(1)</script>Pembahasan latihan kuis mobile lengkap.",
            "registration_url": "",
            "is_featured": True,
        }

        unauth_resp = self.client.post(url, payload, format="json")
        self.assertEqual(unauth_resp.status_code, status.HTTP_401_UNAUTHORIZED)

        self.client.force_authenticate(user=self.owner)
        auth_resp = self.client.post(url, payload, format="json")
        self.assertEqual(auth_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(auth_resp.data["title"], "Asistensi PBP")
        self.assertNotIn("<script>", auth_resp.data["description"])
        self.assertIsNone(auth_resp.data["registration_url"])
        self.assertEqual(auth_resp.data["owner_username"], "burhan")

    def test_toggle_rsvp_endpoint(self) -> None:
        rsvp_url = reverse("events:event_toggle_rsvp", args=[self.event1.id])

        unauth_resp = self.client.post(rsvp_url)
        self.assertEqual(unauth_resp.status_code, status.HTTP_401_UNAUTHORIZED)

        self.client.force_authenticate(user=self.other_user)
        join_resp = self.client.post(rsvp_url)
        self.assertEqual(join_resp.status_code, status.HTTP_200_OK)
        self.assertTrue(join_resp.data["is_rsvped"])
        self.assertEqual(join_resp.data["rsvp_count"], 1)

        leave_resp = self.client.post(rsvp_url)
        self.assertEqual(leave_resp.status_code, status.HTTP_200_OK)
        self.assertFalse(leave_resp.data["is_rsvped"])
        self.assertEqual(leave_resp.data["rsvp_count"], 0)

    def test_only_owner_can_update_or_delete_event(self) -> None:
        detail_url = reverse("events:event_detail", args=[self.event1.id])
        self.client.force_authenticate(user=self.other_user)

        forbidden_patch = self.client.patch(detail_url, {"title": "Diubah Orang Lain"}, format="json")
        self.assertEqual(forbidden_patch.status_code, status.HTTP_403_FORBIDDEN)

        forbidden_del = self.client.delete(detail_url)
        self.assertEqual(forbidden_del.status_code, status.HTTP_403_FORBIDDEN)

        self.client.force_authenticate(user=self.owner)
        ok_patch = self.client.patch(detail_url, {"title": "Workshop Flutter Lanjut"}, format="json")
        self.assertEqual(ok_patch.status_code, status.HTTP_200_OK)
        self.assertEqual(ok_patch.data["title"], "Workshop Flutter Lanjut")

        ok_del = self.client.delete(detail_url)
        self.assertEqual(ok_del.status_code, status.HTTP_204_NO_CONTENT)

    def test_token_logout_revokes_token(self) -> None:
        token_url = reverse("events:login_token")
        login_resp = self.client.post(
            token_url,
            {"username": "burhan", "password": "password123"},
            format="json",
        )
        self.assertEqual(login_resp.status_code, status.HTTP_200_OK)
        token_key = login_resp.data["token"]

        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token_key}")
        logout_resp = self.client.post(reverse("events:api_logout"))
        self.assertEqual(logout_resp.status_code, status.HTTP_204_NO_CONTENT)

        after_resp = self.client.get(reverse("events:current_user"))
        self.assertEqual(after_resp.status_code, status.HTTP_401_UNAUTHORIZED)
