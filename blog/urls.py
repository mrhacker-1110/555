from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('category/<int:id>/', views.category_posts, name='category_posts'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('post/create/', views.post_create, name='post_create'),
    path('post/<int:id>/edit/', views.post_edit, name='post_edit'),
    path('post/<int:id>/delete/', views.post_delete, name='post_delete'),
    path('category/create/', views.category_create, name='category_create'),
    path('category/<int:id>/edit/', views.category_edit, name='category_edit'),
    path('category/<int:id>/delete/', views.category_delete, name='category_delete'),
]