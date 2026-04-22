from django.urls import path
from . import views

urlpatterns = [
    path('', views.Home, name='Home'),
    path('Matches/', views.Matches, name='Matches'),
    path('PointsTable/', views.PointsTable, name='Points Table'),
    path('Teams/', views.Teams, name='Teams'),
    path('Analytics/', views.Analytics, name='Analytics'),
    path('Search/', views.Search, name='Search'),
]