from django.contrib import admin
from django.urls import path
from productos import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('listado/', views.listado, name='listado'),
    path('crear/', views.crear, name='crear'),
    path('eliminar/<int:id>/', views.eliminar, name='eliminar'),
    
]
