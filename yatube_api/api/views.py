"""Вьюсеты для API Yatube."""

from django.http import Http404
from django.shortcuts import get_object_or_404

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from posts.models import Group, Post

from .permissions import IsAuthenticatedAuthorOrReadOnly
from .serializers import CommentSerializer, GroupSerializer, PostSerializer


class AuthorOrReadOnlyViewSet(viewsets.ModelViewSet):
    """Базовый вьюсет с проверкой прав автора."""

    permission_classes = (IsAuthenticatedAuthorOrReadOnly,)


class PostViewSet(AuthorOrReadOnlyViewSet):
    """CRUD для постов.

    Автор поста определяется из request.user при создании.
    Изменять и удалять пост может только его автор.
    """

    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        """Сохраняет новый пост, назначая автором текущего пользователя.

        Args:
            serializer: Валидированный сериализатор поста.
        """

        serializer.save(author=self.request.user)


class CommentViewSet(AuthorOrReadOnlyViewSet):
    """CRUD для комментариев к посту.

    Комментарии фильтруются по post_id, переданному в URL.
    Автор комментария определяется из request.user при создании.
    Изменять и удалять комментарий может только его автор.
    """

    serializer_class = CommentSerializer

    def _get_post(self):
        """Возвращает пост по post_id из URL.

        Raises:
            Http404: Если post_id не передан или пост не найден.
        """

        post_id = self.kwargs.get('post_id')
        if post_id is None:
            raise Http404('post_id не передан в URL')
        return get_object_or_404(Post, pk=post_id)

    def get_queryset(self):
        """Возвращает комментарии к посту из URL.

        Returns:
            QuerySet: Комментарии, относящиеся к посту с post_id.
        """

        return self._get_post().comments.all()

    def perform_create(self, serializer):
        """Сохраняет новый комментарий с автором и постом из запроса.

        Args:
            serializer: Валидированный сериализатор комментария.
        """

        serializer.save(author=self.request.user, post=self._get_post())


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Просмотр групп в режиме только для чтения.

    Группы доступны только аутентифицированным пользователям.
    """

    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = (IsAuthenticated,)
