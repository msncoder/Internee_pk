# ============================================
# FILE: main/urls.py
# ============================================

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('internships/', views.internships, name='internships'),
    path('internship/<int:pk>/', views.internship_detail, name='internship_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
