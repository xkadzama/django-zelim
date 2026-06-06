from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('posts/', views.post_list, name='posts'),
    path('posts/post/<int:pk>', views.post_detail, name='post_detail')
]

