# ============================================
# FILE: main/admin.py
# ============================================

from django.contrib import admin
from .models import Internship, Application, Contact

@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'level', 'duration', 'is_active', 'created_at']
    list_filter = ['category', 'level', 'is_active']
    search_fields = ['title', 'description']

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'internship', 'email', 'status', 'applied_at']
    list_filter = ['status', 'applied_at']
    search_fields = ['full_name', 'email']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'email', 'subject']