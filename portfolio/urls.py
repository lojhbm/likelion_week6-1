# portfolio 앱의 urls.py

from django.urls import path
from portfolio import views

urlpatterns = [
    path("", views.portfolio_list, name="portfolio"),
    path("<int:id>/", views.portfolio_detail, name="portfolio_detail"),
]