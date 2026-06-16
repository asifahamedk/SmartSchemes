from django.urls import path
from . import views

urlpatterns = [
    path('', views.beneficiary_list, name='beneficiary_list'),
    path('add/', views.beneficiary_create, name='beneficiary_create'),
    path('edit/<int:pk>/', views.beneficiary_update, name='beneficiary_update'),
    path('delete/<int:pk>/', views.beneficiary_delete, name='beneficiary_delete'),
]