"""
API 管理后台配置
"""
from django.contrib import admin
from .models import Book, User, Note


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'isbn', 'price', 'created_at']
    search_fields = ['title', 'author', 'isbn']
    list_filter = ['created_at']


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'full_name', 'created_at']
    search_fields = ['username', 'email', 'full_name']
    list_filter = ['created_at']


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'created_at']
    search_fields = ['title', 'content']
    list_filter = ['created_at', 'user']


