# blog/urls.py
from django.urls import path
from . import views

app_name = 'blog'

# urlpatterns = [
#     path("", views.home, name="home"),            # 글 목록 페이지
#     path("<int:pk>/", views.blog_post, name="post"),  # 글 상세 페이지
#     path("create/", views.create, name="create"),
#     path("post_list/", views.post_list, name="post_list"), 
#     path("post_detail/<int:post_id>/", views.post_detail, name="post_detail"), # 추가 
#     path("post_update/<int:id>/", views.post_update, name="post_update"),
#     path("post_delete/<int:pk>/", views.post_delete, name="post_delete"),
# ]

urlpatterns = [
    path("", views.post_list, name="home"),   # 목록
    path("<int:pk>/", views.blog_post, name="post"),  # 상세
    path("create/", views.create, name="create"),
    path("update/<int:pk>/", views.post_update, name="post_update"),
    path("delete/<int:pk>/", views.post_delete, name="post_delete"),
]