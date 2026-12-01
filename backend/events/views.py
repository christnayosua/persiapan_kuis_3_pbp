import uuid

from django.contrib.auth import authenticate
from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly, SAFE_METHODS
from rest_framework.request import Request
from rest_framework.response import Response

from events.models import CampusEvent
from events.permissions import IsOwnerOrReadOnly
from events.serializers import CampusEventSerializer, RegisterSerializer


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticatedOrReadOnly])
def event_list_create(request: Request) -> Response:
    """
    GET  : Mengambil daftar acara publik dengan dukungan query ?search= dan ?category=.
    POST : Membuat acara baru dengan owner diset otomatis ke pengguna terautentikasi.
    """
    if request.method == "GET":
        events = CampusEvent.objects.select_related("owner").prefetch_related("rsvped_by").all()

        search_query = request.query_params.get("search", "").strip()
        if search_query:
            events = events.filter(
                Q(title__icontains=search_query)
                | Q(organizer__icontains=search_query)
                | Q(location__icontains=search_query)
            )

        category_query = request.query_params.get("category", "").strip().lower()
        valid_categories = {choice[0] for choice in CampusEvent.CATEGORY_CHOICES}
        if category_query and category_query in valid_categories:
            events = events.filter(category=category_query)

        serializer = CampusEventSerializer(
            events,
            many=True,
            context={"request": request},
        )
        return Response(serializer.data, status=status.HTTP_200_OK)

    serializer = CampusEventSerializer(
        data=request.data,
        context={"request": request},
    )
    serializer.is_valid(raise_exception=True)
    serializer.save(owner=request.user)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
@permission_classes([IsOwnerOrReadOnly])
def event_detail(request: Request, event_id: uuid.UUID) -> Response:
    """Mengambil detail, memperbarui (PUT/PATCH), atau menghapus (DELETE) satu acara."""
    event = get_object_or_404(
        CampusEvent.objects.select_related("owner").prefetch_related("rsvped_by"),
        pk=event_id,
    )

    if request.method not in SAFE_METHODS:
        if not IsOwnerOrReadOnly().has_object_permission(request, None, event):  # type: ignore[arg-type]
            return Response(
                {"detail": "Anda tidak memiliki izin untuk mengubah acara ini."},
                status=status.HTTP_403_FORBIDDEN,
            )

    if request.method == "GET":
        serializer = CampusEventSerializer(event, context={"request": request})
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == "DELETE":
        event.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    serializer = CampusEventSerializer(
        event,
        data=request.data,
        partial=(request.method == "PATCH"),
        context={"request": request},
    )
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def event_toggle_rsvp(request: Request, event_id: uuid.UUID) -> Response:
    """Toggle status RSVP pengguna aktif pada acara tertentu."""
    event = get_object_or_404(CampusEvent, pk=event_id)

    if event.rsvped_by.filter(pk=request.user.pk).exists():
        event.rsvped_by.remove(request.user)
        is_rsvped = False
    else:
        event.rsvped_by.add(request.user)
        is_rsvped = True

    return Response(
        {
            "event_id": str(event.id),
            "is_rsvped": is_rsvped,
            "rsvp_count": event.rsvped_by.count(),
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
@permission_classes([AllowAny])
def login_token(request: Request) -> Response:
    """Autentikasi username/password dan mengembalikan DRF auth token."""
    username = str(request.data.get("username", "")).strip()
    password = str(request.data.get("password", ""))

    if not username or not password:
        return Response(
            {"detail": "Username dan password wajib diisi."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = authenticate(request=request, username=username, password=password)
    if user is None:
        return Response(
            {"detail": "Username atau password tidak valid."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    token, _ = Token.objects.get_or_create(user=user)
    return Response(
        {"token": token.key, "username": user.username},
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
@permission_classes([AllowAny])
def register_user(request: Request) -> Response:
    """Mendaftarkan pengguna baru sekaligus menerbitkan token autentikasi."""
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    token, _ = Token.objects.get_or_create(user=user)
    return Response(
        {"token": token.key, "username": user.username},
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def current_user(request: Request) -> Response:
    """Mengembalikan ringkasan profil pengguna yang sedang terautentikasi via Token."""
    return Response(
        {
            "username": request.user.username,
            "is_staff": request.user.is_staff,
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def api_logout(request: Request) -> Response:
    """Mencabut DRF auth token milik pengguna yang sedang terautentikasi."""
    if request.auth is not None:
        request.auth.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
