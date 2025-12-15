"""
API 视图
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Book, User, Note
from .serializers import (
    BookSerializer, 
    UserSerializer, 
    NoteSerializer,
    NoteCreateSerializer
)


class BookViewSet(viewsets.ModelViewSet):
    """
    图书视图集
    提供 list, create, retrieve, update, destroy 操作
    """
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """搜索图书"""
        query = request.query_params.get('q', '')
        if query:
            books = self.queryset.filter(
                title__icontains=query
            ) | self.queryset.filter(
                author__icontains=query
            )
        else:
            books = self.queryset.all()
        
        serializer = self.get_serializer(books, many=True)
        return Response(serializer.data)


class UserViewSet(viewsets.ModelViewSet):
    """
    用户视图集
    提供 list, create, retrieve, update, destroy 操作
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
    @action(detail=True, methods=['get'])
    def notes(self, request, pk=None):
        """获取用户的所有笔记"""
        user = self.get_object()
        notes = user.notes.all()
        serializer = NoteSerializer(notes, many=True)
        return Response(serializer.data)


class NoteViewSet(viewsets.ModelViewSet):
    """
    笔记视图集
    提供 list, create, retrieve, update, destroy 操作
    """
    queryset = Note.objects.all()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return NoteCreateSerializer
        return NoteSerializer
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """获取最近的笔记"""
        recent_notes = self.queryset.all()[:5]
        serializer = self.get_serializer(recent_notes, many=True)
        return Response(serializer.data)


