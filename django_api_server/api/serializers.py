"""
API 序列化器
"""
from rest_framework import serializers
from .models import Book, User, Note


class BookSerializer(serializers.ModelSerializer):
    """图书序列化器"""
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'description', 'published_date', 
                  'isbn', 'price', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class UserSerializer(serializers.ModelSerializer):
    """用户序列化器"""
    notes_count = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'full_name', 'bio', 
                  'notes_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_notes_count(self, obj):
        return obj.notes.count()


class NoteSerializer(serializers.ModelSerializer):
    """笔记序列化器"""
    user_username = serializers.ReadOnlyField(source='user.username')
    
    class Meta:
        model = Note
        fields = ['id', 'title', 'content', 'user', 'user_username', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class NoteCreateSerializer(serializers.ModelSerializer):
    """笔记创建序列化器"""
    class Meta:
        model = Note
        fields = ['title', 'content', 'user']


