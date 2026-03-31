from django.contrib import admin
from django.urls import path, include
from pages import views # pages 앱에 views.py를 import함.

urlpatterns = [
    path ("", views.home, name='home'),
]