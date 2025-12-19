from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import History
from .serializers import HistorySerializer


class IsOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Safe methods allowed for owner or admin
        if request.method in permissions.SAFE_METHODS:
            return request.user and (request.user.is_staff or obj.user == request.user)
        # Non-safe (update/delete) allowed for owner or admin
        return request.user and (request.user.is_staff or obj.user == request.user)


class HistoryViewSet(viewsets.ModelViewSet):
    serializer_class = HistorySerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdmin]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return History.objects.all()
        return History.objects.filter(user=user)

    def perform_create(self, serializer):
        # user is set from request
        serializer.save(user=self.request.user)

    def create(self, request, *args, **kwargs):
        # Allow users to create history entries via API when they perform calculations
        return super().create(request, *args, **kwargs)
