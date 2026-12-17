"""Вьюсеты для API Yatube."""

from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from posts.models import Post, Comment, Group

from .permissions import IsAuthorOrReadOnly
from .serializers import PostSerializer, CommentSerializer, GroupSerializer


class PostViewSet(viewsets.ModelViewSet):
    """CRUD для постов.

    Автор поста определяется из request.user при создании.
    Изменять и удалять пост может только его автор.
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        """Сохраняет новый пост, назначая автором текущего пользователя.

        Args:
            serializer: Валидированный сериализатор поста.
        """
        serializer.save(author=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    """CRUD для комментариев к посту.

    Комментарии фильтруются по post_id, переданному в URL.
    Автор комментария определяется из request.user при создании.
    Изменять и удалять комментарий может только его автор.
    """
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsAuthorOrReadOnly]

    def get_queryset(self):
        """Возвращает комментарии к посту из URL.

        Returns:
            QuerySet: Комментарии, относящиеся к посту с post_id.

        Raises:
            Http404: Если пост с указанным post_id не найден.
        """
        post = get_object_or_404(Post, pk=self.kwargs['post_id'])
        return Comment.objects.filter(post=post)

    def perform_create(self, serializer):
        """Сохраняет новый комментарий с автором и постом из запроса.

        Args:
            serializer: Валидированный сериализатор комментария.

        Raises:
            Http404: Если пост с указанным post_id не найден.
        """
        post = get_object_or_404(Post, pk=self.kwargs['post_id'])
        serializer.save(author=self.request.user, post=post)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Просмотр групп в режиме только для чтения.

    Группы доступны только аутентифицированным пользователям.
    """
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
