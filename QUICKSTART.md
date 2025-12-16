# Quick Start Guide

## 🚀 Chạy nhanh trong 3 phút

### Windows

```powershell
# 1. Clone/Download project
cd "d:\Học Kỳ 1 2025-2026\PyThon\WepAppQuanLyChiTieu"

# 2. Tạo virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy file cấu hình
copy .env.example .env

# 5. Chỉnh sửa .env (thay đổi DB credentials)
notepad .env

# 6. Khởi tạo database với dữ liệu mẫu
python init_db.py

# 7. Chạy ứng dụng
python app.py

# Truy cập: http://localhost:5000
```

### Linux/Mac

```bash
# 1. Clone/Download project
cd ~/expense-manager

# 2. Tạo virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy file cấu hình
cp .env.example .env

# 5. Chỉnh sửa .env
nano .env  # hoặc vim .env

# 6. Khởi tạo database
python init_db.py

# 7. Chạy ứng dụng
python app.py

# Truy cập: http://localhost:5000
```

## 🐳 Chạy với Docker (Khuyến nghị)

```bash
# 1. Build và start containers
docker-compose up -d

# 2. Khởi tạo database
docker-compose exec webapp python init_db.py

# 3. Truy cập
# Web: http://localhost:5000
# MySQL: localhost:3306

# 4. Xem logs
docker-compose logs -f

# 5. Stop
docker-compose down
```

## 📝 Đăng nhập Demo

```
Username: demo
Password: demo123
```

## ✅ Checklist

- [ ] Python 3.11+ installed
- [ ] MySQL 8.0+ running (hoặc dùng Docker)
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] .env file configured
- [ ] Database initialized
- [ ] App running on http://localhost:5000

## 🔧 Troubleshooting

### Lỗi MySQL Connection

**Lỗi:**

```
Can't connect to MySQL server
```

**Giải pháp:**

1. Kiểm tra MySQL đang chạy:

   ```bash
   # Windows
   services.msc

   # Linux
   sudo systemctl status mysql
   ```

2. Kiểm tra credentials trong `.env`
3. Tạo database:
   ```sql
   CREATE DATABASE webapp_qlchitieu_db;
   ```

### Lỗi Module Not Found

**Lỗi:**

```
ModuleNotFoundError: No module named 'flask'
```

**Giải pháp:**

1. Activate virtual environment:

   ```bash
   # Windows
   venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```

2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Port Already in Use

**Lỗi:**

```
Address already in use: 5000
```

**Giải pháp:**

1. Kill process trên port 5000:

   ```bash
   # Windows
   netstat -ano | findstr :5000
   taskkill /PID <PID> /F

   # Linux/Mac
   lsof -ti:5000 | xargs kill -9
   ```

2. Hoặc đổi port trong `app.py`:
   ```python
   app.run(port=8000)
   ```

## 📚 Tài liệu

- [README.md](README.md) - Overview
- [docs/USER_GUIDE.md](docs/USER_GUIDE.md) - Hướng dẫn sử dụng
- [docs/API.md](docs/API.md) - API Documentation
- [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) - Deploy guide

## 💡 Tips

1. **Development:**

   - Dùng `FLASK_ENV=development` trong `.env`
   - Auto-reload khi code thay đổi

2. **Production:**

   - Đổi `FLASK_ENV=production`
   - Dùng Gunicorn thay vì Flask dev server
   - Enable HTTPS

3. **Database:**
   - Backup định kỳ
   - Dùng migrations khi thay đổi schema

## 🎯 Next Steps

1. ✅ Chạy app thành công
2. 📖 Đọc [User Guide](docs/USER_GUIDE.md)
3. 🎨 Tùy chỉnh giao diện
4. 🚀 Deploy lên cloud (Render/Heroku)
5. 🔧 Thêm tính năng mới

---

**Chúc bạn code vui vẻ! 🎉**
