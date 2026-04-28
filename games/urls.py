# games/urls.py
from django.urls import path
from . import views

app_name = "games"

urlpatterns = [
    path('', views.game_list, name='game_list'),
    path('<str:game_id>/', views.setlog_view, name='game_detail'),
    path('<str:game_id>/setlog/', views.setlog_view, name='setlog'),
    path('<str:game_id>/write/<int:inning>/', views.create_setlog, name='create_setlog'),
]