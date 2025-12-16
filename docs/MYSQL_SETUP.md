# MySQL Setup Guide

## Windows

### Cài đặt MySQL

1. **Download MySQL:**

   - Truy cập: https://dev.mysql.com/downloads/installer/
   - Chọn "MySQL Installer for Windows"
   - Download bản "mysql-installer-community"

2. **Cài đặt:**

   - Chạy installer
   - Chọn "Developer Default"
   - Nhấn "Execute" để cài đặt
   - Cấu hình:
     - Authentication: "Use Strong Password Encryption"
     - Root Password: Đặt mật khẩu mạnh
     - Windows Service: Chọn "Configure MySQL Server as a Windows Service"

3. **Khởi động MySQL:**

   ```powershell
   # Start service
   net start MySQL80

   # Stop service
   net stop MySQL80
   ```

4. **Test kết nối:**
   ```powershell
   mysql -u root -p
   # Nhập password
   ```

### Tạo Database

```sql
-- Login as root
mysql -u root -p

-- Tạo database
CREATE DATABASE webapp_qlchitieu_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Tạo user
CREATE USER 'expense_user'@'localhost' IDENTIFIED BY 'your_password';

-- Cấp quyền
GRANT ALL PRIVILEGES ON webapp_qlchitieu_db.* TO 'expense_user'@'localhost';
FLUSH PRIVILEGES;

-- Verify
SHOW DATABASES;
USE webapp_qlchitieu_db;
```

### Import Schema

```powershell
# Từ thư mục project
mysql -u root -p webapp_qlchitieu_db < database\schema.sql
```

## Linux (Ubuntu/Debian)

### Cài đặt MySQL

```bash
# Update packages
sudo apt update

# Install MySQL
sudo apt install mysql-server

# Start service
sudo systemctl start mysql
sudo systemctl enable mysql

# Secure installation
sudo mysql_secure_installation
```

### Cấu hình

```bash
# Login as root
sudo mysql

# Tạo database
CREATE DATABASE webapp_qlchitieu_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# Tạo user
CREATE USER 'expense_user'@'localhost' IDENTIFIED BY 'your_password';

# Cấp quyền
GRANT ALL PRIVILEGES ON webapp_qlchitieu_db.* TO 'expense_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### Import Schema

```bash
mysql -u expense_user -p webapp_qlchitieu_db < database/schema.sql
```

## macOS

### Cài đặt với Homebrew

```bash
# Install MySQL
brew install mysql

# Start service
brew services start mysql

# Secure installation
mysql_secure_installation
```

### Cấu hình

```bash
# Login
mysql -u root

# Tạo database
CREATE DATABASE webapp_qlchitieu_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# Tạo user
CREATE USER 'expense_user'@'localhost' IDENTIFIED BY 'your_password';

# Cấp quyền
GRANT ALL PRIVILEGES ON webapp_qlchitieu_db.* TO 'expense_user'@'localhost';
FLUSH PRIVILEGES;
```

## Docker (All Platforms)

### Sử dụng Docker Compose

File `docker-compose.yml` đã có sẵn trong project:

```bash
# Start MySQL container
docker-compose up -d mysql

# Wait for MySQL to be ready
sleep 10

# Import schema
docker-compose exec mysql mysql -u expense_user -pexpense_password webapp_qlchitieu_db < database/schema.sql
```

### MySQL Standalone Container

```bash
# Run MySQL container
docker run --name expense-mysql \
  -e MYSQL_ROOT_PASSWORD=rootpass \
  -e MYSQL_DATABASE=webapp_qlchitieu_db \
  -e MYSQL_USER=expense_user \
  -e MYSQL_PASSWORD=expense_password \
  -p 3306:3306 \
  -v mysql_data:/var/lib/mysql \
  -d mysql:8.0

# Import schema
docker exec -i expense-mysql mysql -u expense_user -pexpense_password webapp_qlchitieu_db < database/schema.sql
```

## Cấu hình .env

Sau khi setup MySQL, cập nhật file `.env`:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=webapp_qlchitieu_db
DB_USER=expense_user
DB_PASSWORD=your_password
```

## Verify Installation

### Test Connection với Python

```python
import pymysql

try:
    connection = pymysql.connect(
        host='localhost',
        port=3306,
        user='expense_user',
        password='your_password',
        database='webapp_qlchitieu_db'
    )
    print("✅ MySQL connection successful!")
    connection.close()
except Exception as e:
    print(f"❌ Connection failed: {e}")
```

### Test với MySQL CLI

```bash
# Connect
mysql -h localhost -P 3306 -u expense_user -p webapp_qlchitieu_db

# List tables
SHOW TABLES;

# Should see:
# +-------------------------------+
# | Tables_in_webapp_qlchitieu_db |
# +-------------------------------+
# | budgets                   |
# | categories                |
# | transactions              |
# | users                     |
# +---------------------------+
```

## Common Issues

### Error: Access denied

**Solution:**

```sql
-- Reset password
ALTER USER 'expense_user'@'localhost' IDENTIFIED BY 'new_password';
FLUSH PRIVILEGES;
```

### Error: Can't connect to MySQL server

**Windows:**

```powershell
# Check service
services.msc
# Tìm "MySQL80" và Start
```

**Linux:**

```bash
# Check status
sudo systemctl status mysql

# Restart
sudo systemctl restart mysql
```

### Error: Database doesn't exist

```sql
-- Create database
CREATE DATABASE webapp_qlchitieu_db;
```

### Port 3306 in use

**Windows:**

```powershell
# Find process
netstat -ano | findstr :3306
taskkill /PID <PID> /F
```

**Linux/Mac:**

```bash
# Find and kill
sudo lsof -i :3306
sudo kill -9 <PID>
```

## MySQL Workbench (GUI Tool)

### Installation

1. Download: https://dev.mysql.com/downloads/workbench/
2. Install và mở Workbench
3. Create new connection:
   - Connection Name: Expense Manager
   - Hostname: localhost
   - Port: 3306
   - Username: expense_user
   - Password: (click "Store in Keychain")

### Import Schema via Workbench

1. Open connection
2. File → Run SQL Script
3. Chọn `database/schema.sql`
4. Execute

## Remote MySQL (Cloud)

### AWS RDS

1. Create RDS instance (MySQL 8.0)
2. Security Group: Allow port 3306
3. Update `.env`:
   ```env
   DB_HOST=your-rds-endpoint.rds.amazonaws.com
   DB_PORT=3306
   ```

### Google Cloud SQL

1. Create Cloud SQL instance
2. Add authorized networks
3. Update `.env` với Cloud SQL IP

### Azure Database for MySQL

1. Create MySQL server
2. Configure firewall rules
3. Update connection string

## Backup & Restore

### Backup

```bash
# Backup database
mysqldump -u expense_user -p webapp_qlchitieu_db > backup.sql

# Backup with timestamp
mysqldump -u expense_user -p webapp_qlchitieu_db > backup_$(date +%Y%m%d).sql
```

### Restore

```bash
# Restore from backup
mysql -u expense_user -p webapp_qlchitieu_db < backup.sql
```

## Performance Tips

1. **Enable Query Cache:**

   ```sql
   SET GLOBAL query_cache_size = 1000000;
   ```

2. **Optimize Tables:**

   ```sql
   OPTIMIZE TABLE transactions;
   ```

3. **Add Indexes:**
   ```sql
   CREATE INDEX idx_transaction_date ON transactions(transaction_date);
   ```

## Security

1. **Strong Passwords:**

   - Use password generators
   - Minimum 12 characters

2. **Limited Privileges:**

   ```sql
   -- Don't use root in production
   -- Use specific user with limited access
   ```

3. **Firewall:**

   - Only allow localhost
   - Use VPN for remote access

4. **Regular Updates:**
   ```bash
   sudo apt update && sudo apt upgrade mysql-server
   ```

---

**MySQL Setup Complete! ✅**
