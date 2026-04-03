# blog/urls.py
from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path("", views.post_list, name="home"),   # 목록
    path("create/", views.create, name="create"),
    path("update/<int:pk>/", views.post_update, name="post_update"),
    path("delete/<int:pk>/", views.post_delete, name="post_delete"),

    path("<int:pk>/", views.blog_post, name="post"),  # 상세

    path('create_comment/<int:id>/', views.create_comment, name='create_comment'),
    path('update_comment/<int:post_id>/<int:com_id>/', views.update_comment, name='update_comment'),
    path('delete_comment/<int:post_id>/<int:com_id>/', views.delete_comment, name='delete_comment'),
]