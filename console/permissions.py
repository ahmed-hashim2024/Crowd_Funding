from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Reading is allowed for everyone, but editing and deletion are restricted to the project owner.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.created_by == request.user