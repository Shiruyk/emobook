"""
API 数据模型
"""
from django.db import models


class Book(models.Model):
    """图书模型"""
    title = models.CharField(max_length=200, verbose_name='标题')
    author = models.CharField(max_length=100, verbose_name='作者')
    description = models.TextField(blank=True, verbose_name='描述')
    published_date = models.DateField(null=True, blank=True, verbose_name='出版日期')
    isbn = models.CharField(max_length=13, unique=True, verbose_name='ISBN')
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0.00, verbose_name='价格')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '图书'
        verbose_name_plural = '图书列表'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class User(models.Model):
    """用户模型"""
    username = models.CharField(max_length=50, unique=True, verbose_name='用户名')
    email = models.EmailField(unique=True, verbose_name='邮箱')
    full_name = models.CharField(max_length=100, blank=True, verbose_name='全名')
    bio = models.TextField(blank=True, verbose_name='个人简介')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户列表'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.username


class Note(models.Model):
    """笔记模型"""
    title = models.CharField(max_length=200, verbose_name='标题')
    content = models.TextField(verbose_name='内容')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes', verbose_name='用户')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '笔记'
        verbose_name_plural = '笔记列表'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


