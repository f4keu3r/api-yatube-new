"""Сериализаторы для моделей приложения posts."""

from rest_framework import serializers

from posts.models import Comment, Group, Post


class AuthorSerializer(serializers.ModelSerializer):
    """Базовый сериализатор с полем author.

    Поле author доступно только для чтения и возвращает username автора.
    """

    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True,
    )

    class Meta:
        abstrtact = True


class PostSerializer(AuthorSerializer):
    """Сериализатор для модели Post.

    Поле author доступно только для чтения и возвращает username автора.
    """

    class Meta:
        model = Post
        # fields = '__all__'  # Можно так
        fields = (
            'id', 'author', 'text', 'image', 'group', 'pub_date')


class CommentSerializer(AuthorSerializer):
    """Сериализатор для модели Comment.

    Поля author и post доступны только для чтения: автор берётся
    из request.user, пост — из URL.
    """

    class Meta:
        model = Comment
        fields = (
            'id', 'author', 'text', 'post', 'created')
        read_only_fields = ('post',)


class GroupSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Group."""

    class Meta:
        model = Group
        # fields = (
        #     'id', 'title', 'slug', 'description')  # по учебнику - правильнее
        fields = '__all__'
