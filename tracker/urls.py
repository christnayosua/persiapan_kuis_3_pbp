from django.urls import path
from tracker.views import show_logs, create_log, delete_log, logs_json, grade_view

# ==============================================================================
# TUGAS 2 (Bagian C): Routing URL Aplikasi Tracker
# ==============================================================================
# Daftarkan rute-rute berikut:
# 1. ''                 -> show_logs    (name='show_logs')
# 2. 'create/'          -> create_log   (name='create_log')
# 3. 'delete/<int:log_id>/' -> delete_log (name='delete_log')
# 4. 'json/'            -> logs_json    (name='logs_json')
# 5. 'grade/'           -> grade_view   (name='grade_view')
# ==============================================================================

app_name = 'tracker'

urlpatterns = [
    # SOLUSI LENGKAP: Rute-rute URL kuis
    path('', show_logs, name='show_logs'),
    path('create/', create_log, name='create_log'),
    path('delete/<int:log_id>/', delete_log, name='delete_log'),
    path('json/', logs_json, name='logs_json'),
    path('grade/', grade_view, name='grade_view'),
]
