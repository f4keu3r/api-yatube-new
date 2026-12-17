"""Права доступа для API Yatube."""

from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Разрешает изменять и удалять объект только его автору.

    Безопасные методы (GET, HEAD, OPTIONS) доступны всем
    аутентифицированным пользователям. Изменение и удаление
    разрешены только автору объекта.
    """
    def has_object_permission(self, request, view, obj):
        """Проверяет права на доступ к конкретному объекту.

        Args:
            request: HTTP-запрос.
            view: Вьюсет, обрабатывающий запрос.
            obj: Объект модели, к которому запрашивается доступ.

        Returns:
            bool: True, если доступ разрешён, иначе False.
        """
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user
