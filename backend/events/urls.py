from django.urls import path

from events import views

app_name = "events"

urlpatterns = [
    path("events/", views.event_list_create, name="event_list_create"),
    path("events/<uuid:event_id>/", views.event_detail, name="event_detail"),
    path("events/<uuid:event_id>/rsvp/", views.event_toggle_rsvp, name="event_toggle_rsvp"),
    path("auth/token/", views.login_token, name="login_token"),
    path("auth/logout/", views.api_logout, name="api_logout"),
    path("auth/register/", views.register_user, name="register_user"),
    path("auth/me/", views.current_user, name="current_user"),
]
