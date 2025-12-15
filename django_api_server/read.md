# 研究领域简述

本项目是一个基于 Django REST Framework 构建的**图书笔记管理系统**。系统主要面向图书阅读与笔记记录场景，允许用户管理图书信息、个人资料以及阅读笔记。通过 RESTful API 提供数据访问接口，支持移动端和 Web 端应用集成。

---

## 实体及字段

### 1. Book（图书）

| 字段名 | 类型 | 说明 |
|--------|------|------|
| `id` | Integer | 主键，自动生成 |
| `title` | CharField(200) | 书名 |
| `author` | CharField(100) | 作者 |
| `description` | TextField | 图书描述（可选） |
| `published_date` | DateField | 出版日期（可选） |
| `isbn` | CharField(13) | ISBN 编号（唯一） |
| `price` | DecimalField(6,2) | 价格 |
| `created_at` | DateTimeField | 创建时间（自动） |
| `updated_at` | DateTimeField | 更新时间（自动） |

---

### 2. User（用户）

| 字段名 | 类型 | 说明 |
|--------|------|------|
| `id` | Integer | 主键，自动生成 |
| `username` | CharField(50) | 用户名（唯一） |
| `email` | EmailField | 邮箱地址（唯一） |
| `full_name` | CharField(100) | 全名（可选） |
| `bio` | TextField | 个人简介（可选） |
| `created_at` | DateTimeField | 创建时间（自动） |
| `updated_at` | DateTimeField | 更新时间（自动） |

---

### 3. Note（笔记）

| 字段名 | 类型 | 说明 |
|--------|------|------|
| `id` | Integer | 主键，自动生成 |
| `title` | CharField(200) | 笔记标题 |
| `content` | TextField | 笔记内容 |
| `user` | ForeignKey → User | 所属用户（外键，级联删除） |
| `created_at` | DateTimeField | 创建时间（自动） |
| `updated_at` | DateTimeField | 更新时间（自动） |

---

## 实体关系

```
User (1) ──────< Note (N)
   │
   └── 一个用户可以拥有多个笔记
```

- **User → Note**：一对多关系，通过 `ForeignKey` 关联，删除用户时级联删除其所有笔记
- **Book**：独立实体，暂未与其他实体建立关联

---

## 应用程序页面列表

### 系统页面

| 页面 | 地址 | HTTP方法 | 描述 |
|------|------|----------|------|
| 管理后台 | `/admin/` | GET | Django 内置管理后台，用于数据管理 |
| API 根目录 | `/api/` | GET | DRF 可浏览 API 入口页面 |

### 图书 API 端点

| 页面 | 地址 | HTTP方法 | 描述 |
|------|------|----------|------|
| 图书列表 | `/api/books/` | GET | 获取所有图书列表 |
| 创建图书 | `/api/books/` | POST | 创建一本新图书 |
| 图书详情 | `/api/books/{id}/` | GET | 获取指定图书的详细信息 |
| 更新图书 | `/api/books/{id}/` | PUT/PATCH | 更新指定图书信息 |
| 删除图书 | `/api/books/{id}/` | DELETE | 删除指定图书 |
| 搜索图书 | `/api/books/search/?q={query}` | GET | 按标题或作者搜索图书 |

### 用户 API 端点

| 页面 | 地址 | HTTP方法 | 描述 |
|------|------|----------|------|
| 用户列表 | `/api/users/` | GET | 获取所有用户列表 |
| 创建用户 | `/api/users/` | POST | 创建一个新用户 |
| 用户详情 | `/api/users/{id}/` | GET | 获取指定用户的详细信息 |
| 更新用户 | `/api/users/{id}/` | PUT/PATCH | 更新指定用户信息 |
| 删除用户 | `/api/users/{id}/` | DELETE | 删除指定用户 |
| 用户笔记 | `/api/users/{id}/notes/` | GET | 获取指定用户的所有笔记 |

### 笔记 API 端点

| 页面 | 地址 | HTTP方法 | 描述 |
|------|------|----------|------|
| 笔记列表 | `/api/notes/` | GET | 获取所有笔记列表 |
| 创建笔记 | `/api/notes/` | POST | 创建一条新笔记 |
| 笔记详情 | `/api/notes/{id}/` | GET | 获取指定笔记的详细信息 |
| 更新笔记 | `/api/notes/{id}/` | PUT/PATCH | 更新指定笔记内容 |
| 删除笔记 | `/api/notes/{id}/` | DELETE | 删除指定笔记 |
| 最近笔记 | `/api/notes/recent/` | GET | 获取最近创建的5条笔记 |

---

## 页面路由配置

### 主路由 (`api_server/urls.py`)

```python
urlpatterns = [
    path('admin/', admin.site.urls),      # Django 管理后台
    path('api/', include('api.urls')),    # API 路由入口
]
```

### API 路由 (`api/urls.py`)

```python
router = DefaultRouter()
router.register(r'books', BookViewSet, basename='book')   # 图书路由
router.register(r'users', UserViewSet, basename='user')   # 用户路由
router.register(r'notes', NoteViewSet, basename='note')   # 笔记路由

urlpatterns = [
    path('', include(router.urls)),
]
```

---

## 视图原型

### 1. BookViewSet（图书视图集）

```python
class BookViewSet(viewsets.ModelViewSet):
    """
    图书视图集
    提供 list, create, retrieve, update, destroy 操作
    """
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """
        搜索图书
        URL: /api/books/search/?q={query}
        功能: 按标题或作者模糊搜索图书
        """
        pass
```

**提供的操作：**
| 操作 | 方法 | URL | 说明 |
|------|------|-----|------|
| list | GET | /api/books/ | 列出所有图书 |
| create | POST | /api/books/ | 创建图书 |
| retrieve | GET | /api/books/{id}/ | 获取单个图书 |
| update | PUT | /api/books/{id}/ | 完整更新图书 |
| partial_update | PATCH | /api/books/{id}/ | 部分更新图书 |
| destroy | DELETE | /api/books/{id}/ | 删除图书 |
| search | GET | /api/books/search/ | 搜索图书 |

---

### 2. UserViewSet（用户视图集）

```python
class UserViewSet(viewsets.ModelViewSet):
    """
    用户视图集
    提供 list, create, retrieve, update, destroy 操作
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
    @action(detail=True, methods=['get'])
    def notes(self, request, pk=None):
        """
        获取用户的所有笔记
        URL: /api/users/{id}/notes/
        功能: 返回指定用户创建的所有笔记
        """
        pass
```

**提供的操作：**
| 操作 | 方法 | URL | 说明 |
|------|------|-----|------|
| list | GET | /api/users/ | 列出所有用户 |
| create | POST | /api/users/ | 创建用户 |
| retrieve | GET | /api/users/{id}/ | 获取单个用户 |
| update | PUT | /api/users/{id}/ | 完整更新用户 |
| partial_update | PATCH | /api/users/{id}/ | 部分更新用户 |
| destroy | DELETE | /api/users/{id}/ | 删除用户 |
| notes | GET | /api/users/{id}/notes/ | 获取用户笔记 |

---

### 3. NoteViewSet（笔记视图集）

```python
class NoteViewSet(viewsets.ModelViewSet):
    """
    笔记视图集
    提供 list, create, retrieve, update, destroy 操作
    """
    queryset = Note.objects.all()
    
    def get_serializer_class(self):
        """根据操作类型返回不同的序列化器"""
        if self.action == 'create':
            return NoteCreateSerializer
        return NoteSerializer
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """
        获取最近的笔记
        URL: /api/notes/recent/
        功能: 返回最近创建的5条笔记
        """
        pass
```

**提供的操作：**
| 操作 | 方法 | URL | 说明 |
|------|------|-----|------|
| list | GET | /api/notes/ | 列出所有笔记 |
| create | POST | /api/notes/ | 创建笔记 |
| retrieve | GET | /api/notes/{id}/ | 获取单个笔记 |
| update | PUT | /api/notes/{id}/ | 完整更新笔记 |
| partial_update | PATCH | /api/notes/{id}/ | 部分更新笔记 |
| destroy | DELETE | /api/notes/{id}/ | 删除笔记 |
| recent | GET | /api/notes/recent/ | 获取最近笔记 |

---

## 路由结构图

```
http://127.0.0.1:8000/
│
├── admin/                          # Django 管理后台
│
└── api/                            # API 根目录 (DRF 可浏览 API)
    │
    ├── books/                      # 图书资源
    │   ├── GET                     → 图书列表
    │   ├── POST                    → 创建图书
    │   ├── {id}/
    │   │   ├── GET                 → 图书详情
    │   │   ├── PUT/PATCH           → 更新图书
    │   │   └── DELETE              → 删除图书
    │   └── search/?q=              → 搜索图书
    │
    ├── users/                      # 用户资源
    │   ├── GET                     → 用户列表
    │   ├── POST                    → 创建用户
    │   ├── {id}/
    │   │   ├── GET                 → 用户详情
    │   │   ├── PUT/PATCH           → 更新用户
    │   │   ├── DELETE              → 删除用户
    │   │   └── notes/              → 用户的笔记列表
    │
    └── notes/                      # 笔记资源
        ├── GET                     → 笔记列表
        ├── POST                    → 创建笔记
        ├── {id}/
        │   ├── GET                 → 笔记详情
        │   ├── PUT/PATCH           → 更新笔记
        │   └── DELETE              → 删除笔记
        └── recent/                 → 最近笔记
```

