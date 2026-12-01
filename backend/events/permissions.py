from rest_framework.permissions import SAFE_METHODS, BasePermission
from rest_framework.request import Request
from rest_framework.views import APIView


class IsOwnerOrReadOnly(BasePermission):
    """
    Membatasi operasi tulis (PUT, PATCH, DELETE) hanya untuk pemilik objek
    atau akun staff/admin, sementara metode aman (GET, HEAD, OPTIONS) dibuka untuk publik.
    """

    def has_permission(self, request: Request, view: APIView) -> bool:
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request: Request, view: APIView, obj: object) -> bool:
        if request.method in SAFE_METHODS:
            return True
        owner = getattr(obj, "owner", None)
        return bool(
            request.user
            and request.user.is_authenticated
            and (owner == request.user or request.user.is_staff)
        )
