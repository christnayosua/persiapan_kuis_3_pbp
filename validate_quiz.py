#!/usr/bin/env python3
"""
Auto-Grader Latihan Kuis Programming 3 PBP (Pacil Event Hub)
=============================================================
Menjalankan suite pengujian Flutter per komponen tugas (Total 100 Poin)
dan memetakan hasilnya ke rubrik penilaian PBP Fasilkom UI (skala 0.0 - 4.0).

Penggunaan:
    python validate_quiz.py
    python validate_quiz.py --check-backend
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except OSError:
        pass

ROOT_DIR = Path(__file__).resolve().parent
MOBILE_DIR = ROOT_DIR / "mobile"
BACKEND_DIR = ROOT_DIR / "backend"


@dataclass(frozen=True)
class SuiteSpec:
    label: str
    relative_path: str
    max_points: int


@dataclass
class SuiteResult:
    spec: SuiteSpec
    passed: int
    total: int
    score: int
    error_note: str | None = None


SUITES: tuple[SuiteSpec, ...] = (
    SuiteSpec(
        label="Tugas 1: Basic Flutter Widgets (InfoCard, ItemCard, HomeScreen)",
        relative_path="test/grader/task1_basic_widgets_test.dart",
        max_points=20,
    ),
    SuiteSpec(
        label="Tugas 2: Navigation, LeftDrawer, ensureLoggedIn, dan EventDetailScreen",
        relative_path="test/grader/task2_navigation_drawer_test.dart",
        max_points=20,
    ),
    SuiteSpec(
        label="Tugas 3: EventFormScreen & Validasi Input",
        relative_path="test/grader/task3_event_form_test.dart",
        max_points=20,
    ),
    SuiteSpec(
        label="Tugas 4: Model json_serializable, ApiClient, & AuthState",
        relative_path="test/grader/task4_api_integration_auth_test.dart",
        max_points=20,
    ),
    SuiteSpec(
        label="Tugas 5A: Async FutureBuilder, Search, Retry, & RSVP UI",
        relative_path="test/grader/task5_async_screens_test.dart",
        max_points=15,
    ),
    SuiteSpec(
        label="Tugas 5B: Unit & Widget Test Mandiri (test/student_test.dart)",
        relative_path="test/student_test.dart",
        max_points=5,
    ),
)


def find_flutter_executable() -> str | None:
    if os.name == "nt":
        return shutil.which("flutter.bat") or shutil.which("flutter")
    return shutil.which("flutter")


def find_backend_python() -> str:
    candidates = [
        BACKEND_DIR / ".venv" / "Scripts" / "python.exe",
        BACKEND_DIR / ".venv" / "bin" / "python",
        ROOT_DIR / ".venv" / "Scripts" / "python.exe",
        ROOT_DIR / ".venv" / "bin" / "python",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate)
    return sys.executable


def run_flutter_suite(flutter_exe: str, spec: SuiteSpec) -> SuiteResult:
    test_file = MOBILE_DIR / spec.relative_path
    if not test_file.is_file():
        return SuiteResult(
            spec=spec,
            passed=0,
            total=0,
            score=0,
            error_note=f"Berkas test tidak ditemukan: {spec.relative_path}",
        )

    args = [flutter_exe, "test", "--machine", spec.relative_path]
    cmd = ["cmd", "/c", *args] if os.name == "nt" else args

    proc = subprocess.run(
        cmd,
        cwd=MOBILE_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=180,
    )

    visible_tests: dict[int, str] = {}
    compile_or_load_error: str | None = None

    for raw_line in proc.stdout.splitlines():
        line = raw_line.strip()
        if not line.startswith("{"):
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue

        event_type = event.get("type")
        if event_type == "error":
            err_msg = str(event.get("error", "")).strip()
            if err_msg and compile_or_load_error is None:
                compile_or_load_error = err_msg.splitlines()[0]
        elif event_type == "testDone":
            test_id = event.get("testID")
            is_hidden = bool(event.get("hidden", False))
            result = str(event.get("result", ""))
            if not is_hidden and isinstance(test_id, int):
                visible_tests[test_id] = result

    total = len(visible_tests)
    passed = sum(1 for res in visible_tests.values() if res == "success")

    if total == 0:
        note = compile_or_load_error or f"Tidak ada test yang dapat dieksekusi (exit {proc.returncode})."
        return SuiteResult(spec=spec, passed=0, total=0, score=0, error_note=note)

    if passed == total:
        score = spec.max_points
    elif passed == 0:
        score = 0
    else:
        score = round(spec.max_points * passed / total)

    return SuiteResult(spec=spec, passed=passed, total=total, score=score)


def map_pbp_rubric(total_score: int) -> tuple[str, str]:
    if total_score == 100:
        return (
            "3.5 - 4.0 (Expected / Exceeds Expectation)",
            "Seluruh spesifikasi fungsional lulus 100%. Nilai 4.0 diberikan oleh penilai bila kode bersih, modular, dan menangani edge case secara defensif.",
        )
    if total_score >= 85:
        return (
            "3.5 (Expected)",
            "Hampir seluruh instruksi berjalan baik tanpa kendala berarti.",
        )
    if total_score >= 70:
        return (
            "3.0 (Good)",
            "Mayoritas fitur fungsional berjalan, namun masih terdapat komponen atau edge case yang belum lengkap.",
        )
    if total_score >= 45:
        return (
            "2.0 (Fair)",
            "Implementasi baru selesai sebagian; beberapa integrasi form, state, atau API masih gagal.",
        )
    if total_score >= 1:
        return (
            "1.0 (Poor)",
            "Pekerjaan belum lengkap; mayoritas kriteria kuis masih gagal atau belum diimplementasikan.",
        )
    return (
        "0.0 (Failed)",
        "Belum dikerjakan atau seluruh pengujian masih gagal dijalankan.",
    )


def run_backend_check() -> bool:
    print("\n[Backend DRF] Memeriksa Django REST Framework (backend/)...")
    if not (BACKEND_DIR / "manage.py").is_file():
        print("   FAIL: backend/manage.py tidak ditemukan.")
        return False

    py_exe = find_backend_python()
    print(f"   Menggunakan Python: {py_exe}")

    check_proc = subprocess.run(
        [py_exe, "manage.py", "check"],
        cwd=BACKEND_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
    )
    if check_proc.returncode != 0:
        print("   FAIL: python manage.py check gagal:")
        print(check_proc.stdout or check_proc.stderr)
        return False

    test_proc = subprocess.run(
        [py_exe, "manage.py", "test", "events"],
        cwd=BACKEND_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )
    if test_proc.returncode != 0:
        print("   FAIL: python manage.py test events gagal:")
        print(test_proc.stdout)
        print(test_proc.stderr)
        return False

    print("   PASS: Django check (0 issues) dan seluruh DRF API tests lulus.")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Auto-Grader Latihan Kuis Programming 3 PBP (Pacil Event Hub)."
    )
    parser.add_argument(
        "--check-backend",
        action="store_true",
        help="Sekaligus menjalankan manage.py check dan test suite DRF backend.",
    )
    args = parser.parse_args()

    print("=" * 72)
    print("   AUTO-GRADER LATIHAN KUIS 3 PBP: PACIL EVENT HUB (FLUTTER & DRF)")
    print("=" * 72)

    backend_ok = True
    if args.check_backend:
        backend_ok = run_backend_check()

    flutter_exe = find_flutter_executable()
    if flutter_exe is None:
        print("\nERROR: Command 'flutter' tidak ditemukan di PATH.")
        print("Pastikan Flutter SDK sudah terpasang dan ditambahkan ke PATH.")
        return 1

    if not MOBILE_DIR.is_dir():
        print(f"\nERROR: Direktori {MOBILE_DIR} tidak ditemukan.")
        return 1

    results: list[SuiteResult] = []
    for idx, spec in enumerate(SUITES, start=1):
        print(f"\n[{idx}/{len(SUITES)}] {spec.label}...")
        res = run_flutter_suite(flutter_exe, spec)
        results.append(res)

        if res.error_note:
            print(f"   FAIL (0/{spec.max_points} Poin) -> {res.error_note}")
        elif res.score == spec.max_points:
            print(
                f"   PASS ({res.passed}/{res.total} tests) -> "
                f"{res.score}/{spec.max_points} Poin"
            )
        elif res.score == 0:
            print(
                f"   FAIL ({res.passed}/{res.total} tests) -> "
                f"0/{spec.max_points} Poin"
            )
        else:
            print(
                f"   PARTIAL ({res.passed}/{res.total} tests) -> "
                f"{res.score}/{spec.max_points} Poin"
            )

    total_score = sum(r.score for r in results)
    rubric_band, rubric_note = map_pbp_rubric(total_score)

    print("\n" + "=" * 72)
    print(f"SKOR AKHIR FLUTTER : {total_score} / 100 Poin")
    print(f"KONVERSI RUBRIK PBP: {rubric_band}")
    print(f"CATATAN            : {rubric_note}")
    if args.check_backend:
        print(f"STATUS BACKEND DRF : {'PASS' if backend_ok else 'FAIL'}")
    print("=" * 72)

    return 0 if (total_score == 100 and backend_ok) else 1


if __name__ == "__main__":
    raise SystemExit(main())
