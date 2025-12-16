# 🎉 Dự án đã được tạo thành công!

## 📦 Đã tạo gì?

Một webapp quản lý chi tiêu hoàn chỉnh với đầy đủ tính năng như Momo:

### ✨ Tính năng chính:

- ✅ Đăng ký/Đăng nhập người dùng
- ✅ Quản lý thu/chi tiêu
- ✅ Dashboard với biểu đồ phân tích
- ✅ Quét QR code để thanh toán
- ✅ Phân loại theo danh mục
- ✅ Giao diện đẹp mắt, responsive
- ✅ Sẵn sàng deploy lên cloud

### 🛠️ Công nghệ:

- **Backend**: Python 3.11 + Flask
- **Database**: MySQL 8.0
- **Frontend**: Bootstrap 5 + Chart.js
- **QR**: HTML5-QRCode + OpenCV
- **DevOps**: Docker + CI/CD (GitHub Actions)
- **Cloud**: Render (hỗ trợ)

## 🚀 Bắt đầu nhanh

### Cách 1: Chạy trực tiếp

```bash
# 1. Tạo và activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 2. Cài dependencies
pip install -r requirements.txt

# 3. Cấu hình database
# Sửa file .env với thông tin MySQL của bạn
copy .env.example .env
notepad .env

# 4. Khởi tạo database
python init_db.py

# 5. Chạy ứng dụng
python app.py

# Truy cập: http://localhost:5000
```

### Cách 2: Dùng Docker (Khuyến nghị)

```bash
# 1. Chạy containers
docker-compose up -d

# 2. Khởi tạo database
docker-compose exec webapp python init_db.py

# 3. Truy cập
# http://localhost:5000
```

## 👤 Tài khoản Demo

```
Username: demo
Password: demo123
```

## 📚 Tài liệu

- **[README.md](README.md)** - Tổng quan dự án
- **[QUICKSTART.md](QUICKSTART.md)** - Hướng dẫn nhanh
- **[docs/USER_GUIDE.md](docs/USER_GUIDE.md)** - Hướng dẫn sử dụng
- **[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)** - Deploy lên Render
- **[docs/API.md](docs/API.md)** - API Documentation
- **[docs/MYSQL_SETUP.md](docs/MYSQL_SETUP.md)** - Cài đặt MySQL
- **[docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md)** - Cấu trúc dự án

## 📁 Cấu trúc Files

```
├── app.py                  # Main Flask app
├── models.py              # Database models
├── config.py              # Configuration
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
│
├── templates/             # HTML templates
│   ├── base.html
│   ├── dashboard.html
│   ├── transactions.html
│   ├── qr_payment.html
│   └── ...
│
├── database/
│   └── schema.sql         # MySQL schema
│
├── docker-compose.yml     # Docker setup
├── Dockerfile
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml      # CI/CD pipeline
│
└── docs/                  # Documentation
```

## 🎯 Các bước tiếp theo

### 1. Cài đặt MySQL (nếu chưa có)

Xem: [docs/MYSQL_SETUP.md](docs/MYSQL_SETUP.md)

### 2. Cấu hình môi trường

```bash
# Copy và chỉnh sửa .env
copy .env.example .env

# Sửa thông tin database trong .env:
DB_HOST=localhost
DB_PORT=3306
DB_NAME=expense_manager
DB_USER=root
DB_PASSWORD=your_password
```

### 3. Khởi tạo Database

```bash
# Tạo database trong MySQL
CREATE DATABASE webapp_qlchitieu_db;

# Chạy script khởi tạo
python init_db.py
```

### 4. Test ứng dụng

```bash
# Chạy app
python app.py

# Hoặc với Docker
docker-compose up

# Truy cập: http://localhost:5000
```

### 5. Deploy lên Cloud

Xem: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

## 🔧 Troubleshooting

### ❌ Lỗi MySQL Connection

```
Can't connect to MySQL server
```

**Giải pháo:**

- Kiểm tra MySQL đang chạy
- Kiểm tra username/password trong .env
- Tạo database: `CREATE DATABASE webapp_qlchitieu_db;`

### ❌ Lỗi Module Not Found

```
ModuleNotFoundError: No module named 'flask'
```

**Giải pháp:**

```bash
# Activate virtual environment
venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

### ❌ Port Already in Use

```
Address already in use: 5000
```

**Giải pháp:**

```bash
# Windows: Kill process
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Hoặc đổi port trong app.py
app.run(port=8000)
```

## 💡 Tips

1. **Dùng Docker** - Dễ dàng, không cần cài MySQL riêng
2. **Đọc USER_GUIDE.md** - Hướng dẫn chi tiết cách sử dụng
3. **Test với tài khoản demo** - Có sẵn dữ liệu mẫu
4. **Deploy lên Render** - Free tier, dễ setup

## 🌟 Tính năng nổi bật

### Dashboard Trực quan

- Thống kê thu/chi tháng này
- Biểu đồ xu hướng 12 tháng
- Phân tích chi tiêu theo danh mục
- Giao dịch gần đây

### QR Payment

- Tạo mã QR cho thanh toán
- Quét QR bằng camera
- Thanh toán nhanh chóng

### Responsive Design

- Hoạt động tốt trên mobile
- Giao diện đẹp mắt
- Hiệu ứng gradient

## 📊 Demo Screenshots

Xem giao diện tại: http://localhost:5000 (sau khi chạy)

## 🚀 Deploy lên Production

### Render (Miễn phí)

1. Push code lên GitHub
2. Kết nối với Render
3. Cấu hình environment variables
4. Auto-deploy

Chi tiết: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

### Heroku

```bash
heroku create expense-manager
git push heroku main
```

### AWS/Azure/Google Cloud

Dùng Docker image từ `Dockerfile`

## 🤝 Đóng góp

Contributions welcome!

1. Fork repo
2. Create branch: `git checkout -b feature/AmazingFeature`
3. Commit: `git commit -m 'Add AmazingFeature'`
4. Push: `git push origin feature/AmazingFeature`
5. Open Pull Request

## 📝 License

MIT License - Xem [LICENSE](LICENSE)

## 👨‍💻 Contact

- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🙏 Credits

- Flask Framework
- Bootstrap 5
- Chart.js
- Font Awesome
- OpenCV

---

<div align="center">
  <h3>🎉 Chúc bạn code vui vẻ!</h3>
  <p>Nếu project hữu ích, đừng quên star ⭐ trên GitHub nhé!</p>
</div>
