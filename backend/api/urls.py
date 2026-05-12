from django.urls import path
from .views import *

urlpatterns = [
    path('pengaduan/', get_pengaduan),
    path('pengaduan/add/', add_pengaduan),
    path('pengaduan/update/<int:pk>/', update_pengaduan),
    path('pengaduan/delete/<int:pk>/', delete_pengaduan),
]