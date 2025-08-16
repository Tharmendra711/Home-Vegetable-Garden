from django.urls import path
from . import views

app_name = 'crop_planner'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/calculate/', views.calculate_plants, name='calculate_plants'),
    path('api/crops/', views.crop_list, name='crop_list'),
]
