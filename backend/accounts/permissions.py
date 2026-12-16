from rest_framework.permissions import BasePermission


class IsTeacher(BasePermission):
    """Доступ только для учителей."""

    message = "Доступно только учителям."

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.is_teacher)


class IsStudent(BasePermission):
    """Доступ только для учеников."""

    message = "Доступно только ученикам."

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.is_student)