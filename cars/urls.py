
from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list, name='car_list'),
    path('add/', views.car_add, name='car_add'),
    path('edit/<int:pk>/', views.car_edit, name='car_edit'),
    path('delete/<int:pk>/', views.car_delete, name='car_delete'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('detail/<int:pk>/', views.car_detail, name='car_detail'),
]

