# Hướng dẫn Deploy lên Render

## 📋 Yêu cầu

- Tài khoản GitHub
- Tài khoản Render (miễn phí): https://render.com
- Code đã push lên GitHub repository

## 🚀 Các bước Deploy

### Bước 1: Chuẩn bị Repository

1. **Push code lên GitHub:**

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/username/expense-manager.git
git push -u origin main
```

2. **Đảm bảo có các file:**
   - `requirements.txt`
   - `Dockerfile`
   - `render.yaml`
   - `.env.example`

### Bước 2: Tạo MySQL Database

1. Đăng nhập vào [Render Dashboard](https://dashboard.render.com)

2. Click **"New +"** → **"MySQL"**

3. Cấu hình database:

   - **Name**: `expense-manager-db`
   - **Database**: `webapp_qlchitieu_db`
   - **User**: `expense_user`
   - **Region**: Singapore (hoặc gần nhất)
   - **Plan**: Free

4. Click **"Create Database"**

5. **Lưu lại thông tin kết nối:**
   - Internal Database URL
   - External Database URL
   - Username
   - Password

### Bước 3: Import Database Schema

1. Kết nối đến MySQL database:

**Option 1: Sử dụng MySQL Workbench**

```
Host: [External hostname]
Port: [External port]
Username: expense_user
Password: [Your password]
```

**Option 2: Sử dụng MySQL CLI**

```bash
mysql -h [hostname] -P [port] -u expense_user -p webapp_qlchitieu_db < database/schema.sql
```

2. Verify database đã được tạo:

```sql
SHOW TABLES;
```

### Bước 4: Deploy Web Service

1. Quay lại [Render Dashboard](https://dashboard.render.com)

2. Click **"New +"** → **"Web Service"**

3. **Connect Repository:**

   - Click "Connect GitHub"
   - Authorize Render
   - Chọn repository `expense-manager`

4. **Cấu hình Web Service:**

   **Basic Settings:**

   - **Name**: `expense-manager`
   - **Region**: Singapore
   - **Branch**: `main`
   - **Root Directory**: (để trống)
   - **Runtime**: Python 3

   **Build Settings:**

   - **Build Command**:

     ```bash
     pip install -r requirements.txt
     ```

   - **Start Command**:
     ```bash
     gunicorn --bind 0.0.0.0:$PORT --workers 4 --timeout 120 app:app
     ```

   **Plan:**

   - Chọn **Free** (hoặc paid plan nếu cần)

5. **Thêm Environment Variables:**

   Click **"Advanced"** → **"Add Environment Variable"**

   | Key              | Value                        |
   | ---------------- | ---------------------------- |
   | `FLASK_ENV`      | `production`                 |
   | `SECRET_KEY`     | [Generate random string]     |
   | `JWT_SECRET_KEY` | [Generate random string]     |
   | `DATABASE_URL`   | [Copy từ MySQL Internal URL] |
   | `DB_HOST`        | [MySQL hostname]             |
   | `DB_PORT`        | [MySQL port]                 |
   | `DB_NAME`        | `webapp_qlchitieu_db`        |
   | `DB_USER`        | `expense_user`               |
   | `DB_PASSWORD`    | [MySQL password]             |

   **Generate random keys:**

   ```python
   import secrets
   print(secrets.token_urlsafe(32))
   ```

6. Click **"Create Web Service"**

### Bước 5: Chờ Deploy

1. Render sẽ tự động:

   - Clone repository
   - Install dependencies
   - Build application
   - Deploy

2. Theo dõi logs trong **"Logs"** tab

3. Deploy hoàn tất khi thấy:
   ```
   ==> Your service is live 🎉
   ```

### Bước 6: Khởi tạo Database

1. Mở **"Shell"** tab trong Render

2. Chạy lệnh khởi tạo:
   ```bash
   python init_db.py
   ```

### Bước 7: Truy cập ứng dụng

1. URL ứng dụng: `https://expense-manager.onrender.com`

2. Đăng nhập với tài khoản demo:
   - Username: `demo`
   - Password: `demo123`

## 🔧 Cấu hình nâng cao

### Auto Deploy từ GitHub

1. Trong Render Dashboard → Web Service Settings

2. **"Auto-Deploy"** → Enable

3. Mỗi khi push code lên GitHub, Render sẽ tự động deploy

### Custom Domain

1. Settings → **"Custom Domain"**

2. Add domain: `expense.yourdomain.com`

3. Cấu hình DNS:
   ```
   Type: CNAME
   Name: expense
   Value: expense-manager.onrender.com
   ```

### Environment Groups

1. Dashboard → **"Environment Groups"**

2. Tạo group cho shared variables

3. Link group với multiple services

## 🐛 Troubleshooting

### Lỗi Database Connection

**Triệu chứng:**

```
sqlalchemy.exc.OperationalError: (2003, "Can't connect to MySQL server")
```

**Giải pháp:**

1. Kiểm tra `DATABASE_URL` đúng format:
   ```
   mysql+pymysql://user:pass@host:port/dbname
   ```
2. Sử dụng **Internal Database URL**
3. Verify database đang running

### Lỗi Module Not Found

**Triệu chứng:**

```
ModuleNotFoundError: No module named 'flask'
```

**Giải pháp:**

1. Kiểm tra `requirements.txt` đầy đủ
2. Clear build cache: Settings → "Clear build cache & deploy"

### App Không Khởi động

**Triệu chứng:**

```
Address already in use
```

**Giải pháp:**

1. Đảm bảo sử dụng `$PORT` environment variable:
   ```python
   app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
   ```
2. Hoặc dùng Gunicorn với `$PORT`

### Timeout khi Deploy

**Triệu chứng:**

```
Build exceeded maximum time
```

**Giải pháp:**

1. Upgrade plan (Free plan có giới hạn)
2. Optimize dependencies
3. Use Docker build (faster)

## 📊 Monitoring

### View Logs

1. Dashboard → Service → **"Logs"**

2. Filter logs:
   - All logs
   - Build logs
   - Deploy logs
   - Runtime logs

### Metrics

1. Dashboard → Service → **"Metrics"**

2. Xem:
   - CPU usage
   - Memory usage
   - Request count
   - Response time

### Alerts

1. Settings → **"Alerts"**

2. Configure alerts for:
   - Deploy failures
   - High CPU/Memory
   - Service down

## 💰 Chi phí

### Free Plan

- Web Service: 750 hours/month
- MySQL: 1GB storage, 90 days
- Auto-sleep sau 15 phút không activity

### Paid Plans

- Starter ($7/month): No sleep, more resources
- Pro ($25/month): Better performance, priority support
- Enterprise: Custom pricing

## 🔐 Bảo mật

### Environment Variables

- Không commit `.env` file
- Sử dụng Render Environment Variables
- Rotate secrets định kỳ

### HTTPS

- Render tự động cấu hình HTTPS
- Certificate auto-renewal

### Database Security

- Sử dụng Internal URL khi có thể
- Strong passwords
- Regular backups

## 📝 Best Practices

1. **Version Control:**

   - Tag releases
   - Use semantic versioning
   - Maintain CHANGELOG

2. **Monitoring:**

   - Set up alerts
   - Monitor logs regularly
   - Track performance metrics

3. **Backups:**

   - Regular database backups
   - Export data periodically
   - Test restore procedures

4. **Updates:**
   - Keep dependencies updated
   - Test before deploying
   - Use staging environment

## 🆘 Support

- Render Docs: https://render.com/docs
- Community Forum: https://community.render.com
- Support Email: support@render.com

---

**Chúc bạn deploy thành công! 🚀**
