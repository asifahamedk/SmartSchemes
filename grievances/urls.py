from django.urls import path
from . import views

urlpatterns = [
    path('', views.grievance_list, name='grievance_list'),
    path('add/', views.grievance_create, name='grievance_create'),
    path('edit/<int:pk>/', views.grievance_edit, name='grievance_edit'),
    path('delete/<int:pk>/', views.grievance_delete, name='grievance_delete'),

    path(
        'status/<int:pk>/',
        views.update_status,
        name='update_status'
    ),
]