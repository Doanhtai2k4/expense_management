# Expense Manager - WebApp Quản Lý Chi Tiêu

<div align="center">
  <h1>💰 Expense Manager</h1>
  <p>Ứng dụng web quản lý chi tiêu cá nhân hiện đại với Flask & MySQL</p>
  
  ![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
  ![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
  ![MySQL](https://img.shields.io/badge/MySQL-8.0-orange.svg)
  ![License](https://img.shields.io/badge/License-MIT-yellow.svg)
</div>

## ✨ Tính năng

### 🔐 Quản lý người dùng

- Đăng ký và đăng nhập an toàn
- Mã hóa mật khẩu với Bcrypt
- Quản lý phiên đăng nhập với Flask-Login

### 💸 Quản lý giao dịch

- ✅ Thêm/sửa/xóa giao dịch thu/chi
- 📊 Phân loại theo danh mục
- 🗓️ Theo dõi theo thời gian
- 💳 Nhiều phương thức thanh toán

### 📱 Thanh toán QR Code

- 🔲 Tạo mã QR thanh toán
- 📷 Quét mã QR với camera
- ⚡ Thanh toán nhanh chóng

### 📈 Dashboard & Báo cáo

- 📊 Biểu đồ trực quan với Chart.js
- 💹 Phân tích xu hướng thu chi
- 🥧 Thống kê theo danh mục
- 📉 Báo cáo chi tiết

### 🎨 Giao diện

- 🎯 Responsive design (mobile-friendly)
- 🌈 UI hiện đại với Bootstrap 5
- ⚡ Hiệu ứng mượt mà
- 🎭 Dark/Light gradient theme

## 🛠️ Công nghệ sử dụng

### Backend

- **Flask** - Web framework Python
- **SQLAlchemy** - ORM cho database
- **MySQL** - Cơ sở dữ liệu
- **Flask-Login** - Quản lý authentication
- **Bcrypt** - Mã hóa mật khẩu

### Data Processing

- **Pandas** - Xử lý và phân tích dữ liệu
- **NumPy** - Tính toán số học
- **OpenCV** - Xử lý QR code

### Frontend

- **Bootstrap 5** - CSS Framework
- **Chart.js** - Thư viện vẽ biểu đồ
- **Font Awesome** - Icons
- **HTML5-QRCode** - QR Scanner

### DevOps

- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration
- **GitHub Actions** - CI/CD
- **Render** - Cloud deployment

## 📦 Cài đặt

### Yêu cầu hệ thống

- Python 3.11+
- MySQL 8.0+
- Git

### 1. Clone repository

```bash
git clone https://github.com/yourusername/expense-manager.git
cd expense-manager
```

### 2. Tạo môi trường ảo

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 4. Cấu hình database

Tạo file `.env` từ `.env.example`:

```bash
cp .env.example .env
```

Chỉnh sửa file `.env`:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
DB_HOST=localhost
DB_PORT=3306
DB_NAME=webapp_qlchitieu_db
DB_USER=root
DB_PASSWORD=your-password
```

### 5. Tạo database

```bash
# Đăng nhập MySQL
mysql -u root -p

# Chạy script tạo database
mysql -u root -p < database/schema.sql
```

### 6. Chạy ứng dụng

```bash
python app.py
```

Truy cập: http://localhost:5000

## 🐳 Chạy với Docker

### 1. Build và chạy với Docker Compose

```bash
docker-compose up -d
```

### 2. Truy cập ứng dụng

- Web: http://localhost:5000
- MySQL: localhost:3306

### 3. Xem logs

```bash
docker-compose logs -f webapp
```

### 4. Dừng containers

```bash
docker-compose down
```

## 🚀 Deployment lên Render

### 1. Tạo tài khoản Render

Đăng ký tại: https://render.com

### 2. Tạo MySQL Database

1. Dashboard → New → MySQL
2. Lưu lại thông tin connection

### 3. Deploy Web Service

1. Dashboard → New → Web Service
2. Connect GitHub repository
3. Cấu hình:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn --bind 0.0.0.0:$PORT app:app`

### 4. Cấu hình Environment Variables

Thêm các biến môi trường:

```
FLASK_ENV=production
SECRET_KEY=your-production-secret
DATABASE_URL=mysql://user:pass@host:port/dbname
```

### 5. Deploy

Click "Create Web Service" để deploy!

## 🔄 CI/CD với GitHub Actions

### 1. Cấu hình Secrets

Vào GitHub repo → Settings → Secrets:

```
DOCKER_USERNAME=your-dockerhub-username
DOCKER_PASSWORD=your-dockerhub-token
RENDER_DEPLOY_HOOK=your-render-deploy-hook-url
```

### 2. Workflow tự động

Khi push code lên branch `main`:

1. ✅ Chạy tests
2. 🏗️ Build Docker image
3. 📤 Push lên Docker Hub
4. 🚀 Deploy lên Render

## 📊 Database Schema

```sql
users
├── id (PK)
├── username (unique)
├── email (unique)
├── password_hash
├── full_name
├── balance
└── created_at

categories
├── id (PK)
├── user_id (FK)
├── name
├── type (income/expense)
├── icon
└── color

transactions
├── id (PK)
├── user_id (FK)
├── category_id (FK)
├── type (income/expense)
├── amount
├── description
├── transaction_date
└── payment_method

budgets
├── id (PK)
├── user_id (FK)
├── category_id (FK)
├── amount
├── period
└── start_date/end_date
```

## 📱 Screenshots

### Dashboard

![Dashboard](docs/screenshots/dashboard.png)

### Giao dịch

![Transactions](docs/screenshots/transactions.png)

### QR Payment

![QR Payment](docs/screenshots/qr-payment.png)

## 🧪 Testing

```bash
# Chạy tests
pytest

# Với coverage
pytest --cov=. --cov-report=html
```

## 🤝 Đóng góp

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork repository
2. Tạo branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Tạo Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Your Name**

- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🙏 Acknowledgments

- Flask Documentation
- Bootstrap 5
- Chart.js
- Font Awesome
- Render Platform

## 📞 Support

Nếu bạn có câu hỏi hoặc gặp vấn đề, vui lòng:

1. Mở issue trên GitHub
2. Email: support@expensemanager.com
3. Tham gia Discord: [link]

---

<div align="center">
  Made with ❤️ by Your Name
  <br>
  ⭐ Star this repo if you find it helpful!
</div>
