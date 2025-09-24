from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from library import views as library_views

router = DefaultRouter()
router.register(r'authors', library_views.AuthorViewSet, basename='author')
router.register(r'books', library_views.BookViewSet, basename='book')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
]
