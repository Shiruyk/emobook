#!/usr/bin/env python
"""
创建示例数据的脚本
运行: python create_sample_data.py
"""
import os
import django

# 设置 Django 环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'api_server.settings')
django.setup()

from api.models import Book, User, Note
from datetime import date

def create_sample_data():
    print("开始创建示例数据...")
    
    # 清除现有数据（可选）
    # Book.objects.all().delete()
    # User.objects.all().delete()
    # Note.objects.all().delete()
    
    # 创建图书
    books_data = [
        {
            'title': 'Python编程：从入门到实践',
            'author': 'Eric Matthes',
            'description': '一本针对所有层次的Python读者而作的Python入门书',
            'isbn': '9787115428028',
            'price': '89.00',
            'published_date': date(2016, 7, 1)
        },
        {
            'title': 'Django企业开发实战',
            'author': '胡阳',
            'description': '高效Python Web框架指南',
            'isbn': '9787121351730',
            'price': '99.00',
            'published_date': date(2018, 12, 1)
        },
        {
            'title': 'React Native开发实战',
            'author': '袁林',
            'description': '使用JavaScript构建原生应用',
            'isbn': '9787115473431',
            'price': '79.00',
            'published_date': date(2018, 5, 1)
        },
        {
            'title': '深入浅出Node.js',
            'author': '朴灵',
            'description': 'Node.js开发实战',
            'isbn': '9787115335500',
            'price': '69.00',
            'published_date': date(2013, 12, 1)
        },
        {
            'title': 'JavaScript高级程序设计',
            'author': 'Nicholas C. Zakas',
            'description': 'JavaScript开发人员必读',
            'isbn': '9787115275790',
            'price': '99.00',
            'published_date': date(2012, 3, 1)
        },
    ]
    
    books = []
    for book_data in books_data:
        book, created = Book.objects.get_or_create(
            isbn=book_data['isbn'],
            defaults=book_data
        )
        books.append(book)
        if created:
            print(f"[+] 创建图书: {book.title}")
        else:
            print(f"[-] 图书已存在: {book.title}")
    
    # 创建用户
    users_data = [
        {
            'username': 'zhangsan',
            'email': 'zhangsan@example.com',
            'full_name': '张三',
            'bio': 'Python开发工程师，热爱编程'
        },
        {
            'username': 'lisi',
            'email': 'lisi@example.com',
            'full_name': '李四',
            'bio': '全栈开发者，喜欢学习新技术'
        },
        {
            'username': 'wangwu',
            'email': 'wangwu@example.com',
            'full_name': '王五',
            'bio': '移动应用开发者'
        },
    ]
    
    users = []
    for user_data in users_data:
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults=user_data
        )
        users.append(user)
        if created:
            print(f"[+] 创建用户: {user.username}")
        else:
            print(f"[-] 用户已存在: {user.username}")
    
    # 创建笔记
    notes_data = [
        {
            'title': 'Python学习笔记',
            'content': 'Python是一门优秀的编程语言，语法简洁优雅。今天学习了列表推导式和装饰器的使用。',
            'user': users[0]
        },
        {
            'title': 'Django REST Framework使用心得',
            'content': 'DRF提供了强大的序列化器和视图集功能，可以快速构建RESTful API。',
            'user': users[0]
        },
        {
            'title': 'React Native入门',
            'content': '使用React Native可以用JavaScript开发原生应用，学习曲线相对平缓。',
            'user': users[1]
        },
        {
            'title': 'JavaScript异步编程',
            'content': 'Promise和async/await让异步代码更加优雅和易读。',
            'user': users[1]
        },
        {
            'title': '移动应用开发经验',
            'content': '开发移动应用需要考虑性能优化、用户体验和适配不同设备。',
            'user': users[2]
        },
    ]
    
    for note_data in notes_data:
        note, created = Note.objects.get_or_create(
            title=note_data['title'],
            user=note_data['user'],
            defaults=note_data
        )
        if created:
            print(f"[+] 创建笔记: {note.title}")
        else:
            print(f"[-] 笔记已存在: {note.title}")
    
    print("\n示例数据创建完成！")
    print(f"图书总数: {Book.objects.count()}")
    print(f"用户总数: {User.objects.count()}")
    print(f"笔记总数: {Note.objects.count()}")
    print("\n你现在可以:")
    print("1. 访问管理后台: http://127.0.0.1:8000/admin/")
    print("2. 访问API浏览器: http://127.0.0.1:8000/api/")
    print("3. 启动移动应用进行测试")

if __name__ == '__main__':
    create_sample_data()

