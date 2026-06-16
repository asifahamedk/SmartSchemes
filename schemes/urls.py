from django.urls import path
from . import views

urlpatterns = [
    path('', views.scheme_list, name='scheme_list'),
    path('add/', views.scheme_create, name='scheme_create'),
    path('edit/<int:pk>/', views.scheme_update, name='scheme_update'),
    path('delete/<int:pk>/', views.scheme_delete, name='scheme_delete'),
]