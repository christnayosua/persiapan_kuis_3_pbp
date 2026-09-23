from django.urls import path
from tracker.views import (
    show_logs,
    create_log,
    edit_log,
    upvote_log,
    delete_log,
    logs_json,
    grade_view,
)

# ==============================================================================
# TUGAS 2 (Bagian C): Routing URL Aplikasi Tracker
# ==============================================================================
# Daftarkan rute-rute berikut menggunakan path converter yang sesuai:
# 1. ''                     -> show_logs    (name='show_logs')
# 2. 'create/'              -> create_log   (name='create_log')
# 3. 'edit/<uuid:log_id>/'   -> edit_log     (name='edit_log')
# 4. 'upvote/<uuid:log_id>/' -> upvote_log   (name='upvote_log')
# 5. 'delete/<uuid:log_id>/' -> delete_log   (name='delete_log')
# 6. 'json/'                -> logs_json    (name='logs_json')
# 7. 'grade/'               -> grade_view   (name='grade_view')
# ==============================================================================

app_name = 'tracker'

urlpatterns = [
    path('', show_logs, name='show_logs'),
    path('create/', create_log, name='create_log'),
    path('edit/<uuid:log_id>/', edit_log, name='edit_log'),
    path('upvote/<uuid:log_id>/', upvote_log, name='upvote_log'),
    path('delete/<uuid:log_id>/', delete_log, name='delete_log'),
    path('json/', logs_json, name='logs_json'),
    path('grade/', grade_view, name='grade_view'),
]
