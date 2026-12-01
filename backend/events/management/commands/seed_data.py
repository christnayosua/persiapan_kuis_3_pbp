from datetime import date, timedelta
from typing import Any

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from events.models import CampusEvent


class Command(BaseCommand):
    help = "Mengisi akun demo dan data awal agenda Fasilkom UI secara idempoten."

    def handle(self, *args: Any, **options: Any) -> None:
        burhan, created_burhan = User.objects.get_or_create(username="burhan")
        if created_burhan or not burhan.has_usable_password():
            burhan.set_password("pbp2026!")
            burhan.save()

        asdos, created_asdos = User.objects.get_or_create(
            username="asdos",
            defaults={"is_staff": True},
        )
        if not asdos.is_staff:
            asdos.is_staff = True
        if created_asdos or not asdos.has_usable_password():
            asdos.set_password("asdos2026!")
        asdos.save()

        base_date = date(2026, 12, 5)
        sample_events = [
            {
                "title": "Asistensi Kuis 3 PBP: Flutter & DRF",
                "organizer": "Tim Asdos PBP Fasilkom UI",
                "category": "asistensi",
                "location": "Lab 1102 Gedung Baru Fasilkom UI",
                "event_date": base_date,
                "capacity": 80,
                "description": (
                    "Sesi pembahasan kontrak API Django REST Framework, serialisasi JSON dengan "
                    "json_serializable, dan manajemen state autentikasi Token pada Flutter."
                ),
                "registration_url": "https://pbp.cs.ui.ac.id/",
                "is_featured": True,
                "owner": asdos,
            },
            {
                "title": "Workshop Git Workflow & CI/CD Mobile",
                "organizer": "RISTEK Fasilkom UI",
                "category": "workshop",
                "location": "Auditorium Gedung B Fasilkom UI",
                "event_date": base_date + timedelta(days=3),
                "capacity": 120,
                "description": (
                    "Praktik langsung branch hygiene, pull request review, dan otomasi pengujian "
                    "serta build APK menggunakan GitHub Actions untuk proyek mobile."
                ),
                "registration_url": "https://ristek.cs.ui.ac.id/",
                "is_featured": True,
                "owner": burhan,
            },
            {
                "title": "Bedah Paper Lab IR: Retrieval Augmented Generation",
                "organizer": "Lab Information Retrieval Fasilkom UI",
                "category": "seminar",
                "location": "Ruang 2301 Gedung A Fasilkom UI",
                "event_date": base_date + timedelta(days=6),
                "capacity": 60,
                "description": (
                    "Diskusi teknik hybrid retrieval, reranking, dan evaluasi akurasi jawaban "
                    "pada sistem Retrieval Augmented Generation skala dokumen akademik."
                ),
                "registration_url": None,
                "is_featured": False,
                "owner": asdos,
            },
            {
                "title": "Tech Talk COMPFEST: Merancang REST API Tangguh",
                "organizer": "COMPFEST Fasilkom UI",
                "category": "seminar",
                "location": "Balairung & Hybrid Zoom Fasilkom UI",
                "event_date": base_date + timedelta(days=10),
                "capacity": 200,
                "description": (
                    "Membahas desain kontrak endpoint RESTful, pencegahan N+1 query di ORM, "
                    "dan strategi versioning API agar kompatibel dengan klien mobile."
                ),
                "registration_url": "https://compfest.id/",
                "is_featured": True,
                "owner": burhan,
            },
            {
                "title": "Klinik Kode SDA: Balanced Tree & Graph Traversal",
                "organizer": "Himpunan Mahasiswa Ilmu Komputer",
                "category": "kompetisi",
                "location": "Lab 1105 Gedung Baru Fasilkom UI",
                "event_date": base_date + timedelta(days=14),
                "capacity": 50,
                "description": (
                    "Latihan pemecahan soal struktur data tingkat lanjut mulai dari AVL tree, "
                    "shortest path Dijkstra, hingga analisis kompleksitas waktu."
                ),
                "registration_url": None,
                "is_featured": False,
                "owner": asdos,
            },
        ]

        created_count = 0
        for item in sample_events:
            event, created = CampusEvent.objects.get_or_create(
                title=item["title"],
                defaults=item,
            )
            if created:
                created_count += 1
                event.rsvped_by.add(burhan)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed selesai: {created_count} acara baru dibuat, "
                f"total {CampusEvent.objects.count()} acara tersedia. "
                "Akun demo: burhan / pbp2026! dan asdos / asdos2026!"
            )
        )
