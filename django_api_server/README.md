# Django API 服务器

这是一个使用 Django REST Framework 构建的 RESTful API 服务器示例。

## 功能特性

- 📚 图书管理 API
- 👤 用户管理 API
- 📝 笔记管理 API
- 🔍 搜索功能
- 🔄 CORS 支持（允许移动应用访问）
- 📊 Django 管理后台

## 技术栈

- Python 3.8+
- Django 4.2.7
- Django REST Framework 3.14.0
- SQLite 数据库

## 快速开始

### 1. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 安装依赖包
pip install -r requirements.txt
```

### 2. 数据库设置

```bash
# 运行数据库迁移
python manage.py makemigrations
python manage.py migrate

# 创建超级用户（用于访问管理后台）
python manage.py createsuperuser
```

### 3. 启动开发服务器

```bash
python manage.py runserver
```

服务器将在 http://127.0.0.1:8000/ 启动

## API 端点

### 图书 API

- `GET /api/books/` - 获取所有图书
- `POST /api/books/` - 创建新图书
- `GET /api/books/{id}/` - 获取单个图书
- `PUT /api/books/{id}/` - 更新图书
- `DELETE /api/books/{id}/` - 删除图书
- `GET /api/books/search/?q={query}` - 搜索图书

### 用户 API

- `GET /api/users/` - 获取所有用户
- `POST /api/users/` - 创建新用户
- `GET /api/users/{id}/` - 获取单个用户
- `PUT /api/users/{id}/` - 更新用户
- `DELETE /api/users/{id}/` - 删除用户
- `GET /api/users/{id}/notes/` - 获取用户的所有笔记

### 笔记 API

- `GET /api/notes/` - 获取所有笔记
- `POST /api/notes/` - 创建新笔记
- `GET /api/notes/{id}/` - 获取单个笔记
- `PUT /api/notes/{id}/` - 更新笔记
- `DELETE /api/notes/{id}/` - 删除笔记
- `GET /api/notes/recent/` - 获取最近的笔记

## 使用示例

### 创建图书

```bash
curl -X POST http://127.0.0.1:8000/api/books/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Python编程",
    "author": "张三",
    "description": "Python入门教程",
    "isbn": "9787111111111",
    "price": "59.00",
    "published_date": "2024-01-01"
  }'
```

### 获取所有图书

```bash
curl http://127.0.0.1:8000/api/books/
```

### 搜索图书

```bash
curl http://127.0.0.1:8000/api/books/search/?q=Python
```

## 管理后台

访问 http://127.0.0.1:8000/admin/ 使用超级用户账号登录管理后台。

在管理后台可以：
- 添加、编辑、删除图书
- 管理用户
- 管理笔记
- 查看所有数据

## API 浏览器

访问 http://127.0.0.1:8000/api/ 可以使用 Django REST Framework 提供的可浏览 API 界面。

## 配置说明

### CORS 设置

默认配置允许所有来源访问 API（开发环境）。生产环境中应该在 `settings.py` 中配置特定的允许来源：

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:8081",
]
```

### 数据库

默认使用 SQLite。如需使用其他数据库（如 PostgreSQL、MySQL），请修改 `settings.py` 中的 `DATABASES` 配置。

## 数据模型

### Book（图书）

- `title` - 标题
- `author` - 作者
- `description` - 描述
- `published_date` - 出版日期
- `isbn` - ISBN 编号
- `price` - 价格

### User（用户）

- `username` - 用户名
- `email` - 邮箱
- `full_name` - 全名
- `bio` - 个人简介

### Note（笔记）

- `title` - 标题
- `content` - 内容
- `user` - 关联用户

## 故障排除

### 端口被占用

如果 8000 端口被占用，可以指定其他端口：

```bash
python manage.py runserver 8080
```

### CORS 错误

确保 `django-cors-headers` 已安装并在 `settings.py` 中正确配置。

### 数据库错误

删除 `db.sqlite3` 文件，重新运行迁移命令。

## 下一步

- 添加身份验证（JWT、OAuth）
- 添加分页
- 添加过滤和排序
- 添加单元测试
- 部署到生产环境


