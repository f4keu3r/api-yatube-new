"""Маршрутизация API Yatube."""

from django.urls import include, path

from rest_framework.authtoken import views as auth_views
from rest_framework.routers import DefaultRouter

from .views import CommentViewSet, GroupViewSet, PostViewSet

API_VERSION = 'v1'

router_v1 = DefaultRouter()
router_v1.register(
    r'posts',
    PostViewSet,
    basename='posts'
)
router_v1.register(
    r'groups',
    GroupViewSet,
    basename='groups'
)
router_v1.register(
    r'posts/(?P<post_id>[0-9]+)/comments',
    CommentViewSet,
    basename='comments'
)
# router_v1.register(
#     r'posts/(?P<post_id>\d+)/comments',
#     CommentViewSet,
#     basename='comments'
# )  # Можно так, но семантически получится шире

v1_urlpatterns = [
    path('api-token-auth/', auth_views.obtain_auth_token),
    path('', include(router_v1.urls)),
]

urlpatterns = [
    path(f'{API_VERSION}/', include(v1_urlpatterns)),
]
