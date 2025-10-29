from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter
from .views import PostViewSet


router = DefaultRouter()
router.register(r'posts',PostViewSet)

urlpatterns = [
    path('',views.post_list,name='post_list'),
    path('post/<int:pk>/', views.post_detail, name ='post_detail'),
    path('post/new/',views.post_create, name='post_create'),
    path('post/<int:pk>/edit/', views.post_update, name='post_update'),
    path('post/<int:pk>/delete/', views.post_delete, name='post_delete'),
    path('api/' ,include(router.urls)),


]