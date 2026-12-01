from rest_framework.permissions import BasePermission


class IsAdminOrTechnician(BasePermission):
    """
    Admins and technicians can perform warehouse operations.
    """

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role in ["admin", "technician"]
        )


class IsAdmin(BasePermission):
    """
    Only administrators can manage user accounts.
    """

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "admin"
        )