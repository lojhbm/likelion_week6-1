# blog/urls.py
from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path("", views.home, name="home"),            # 글 목록 페이지
    path("<int:pk>/", views.blog_post, name="post"),  # 글 상세 페이지
    path("create/", views.create, name="create"),
]