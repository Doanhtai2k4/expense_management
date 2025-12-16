# ===================================================

# HƯỚNG DẪN ĐĂNG KÝ VietQR API MIỄN PHÍ

# ===================================================

## Bước 1: Đăng ký tài khoản

1. Truy cập: https://vietqr.io/
2. Click "Đăng ký" hoặc "Sign Up"
3. Điền thông tin:
   - Email
   - Tên doanh nghiệp/cá nhân
   - Số điện thoại
4. Xác thực email

## Bước 2: Lấy API Credentials

1. Đăng nhập vào Dashboard: https://vietqr.io/dashboard
2. Vào mục "API Keys" hoặc "Tích hợp API"
3. Tạo mới hoặc xem API Key có sẵn
4. Copy 2 thông tin:
   - **Client ID**: Mã định danh ứng dụng
   - **API Key**: Khóa bảo mật

## Bước 3: Cấu hình trong project

### Cách 1: File .env (Khuyến nghị)

1. Tạo file `.env` trong thư mục gốc project (cùng cấp với app.py)
2. Thêm 2 dòng:

```
VIETQR_CLIENT_ID=abc123xyz456
VIETQR_API_KEY=sk_live_xxxxxxxxxxxxxx
```

3. Restart Flask app

### Cách 2: Environment Variables (Windows)

```powershell
$env:VIETQR_CLIENT_ID="abc123xyz456"
$env:VIETQR_API_KEY="sk_live_xxxxxxxxxxxxxx"
python app.py
```

### Cách 3: Environment Variables (Linux/Mac)

```bash
export VIETQR_CLIENT_ID="abc123xyz456"
export VIETQR_API_KEY="sk_live_xxxxxxxxxxxxxx"
python app.py
```

## Bước 4: Test

1. Reload trang web: http://127.0.0.1:5000/qr-payment
2. Quét QR code từ app ngân hàng
3. Xem console log:
   - "🔍 Calling VietQR API..." → API đang được gọi
   - "✅ Account name found: NGUYEN VAN A" → Thành công!

## Gói miễn phí (Free Tier)

- **Giới hạn**: 1,000 requests/tháng
- **Đủ cho**: Học tập, demo, MVP
- **Nâng cấp**: Khi cần nhiều hơn, upgrade lên gói trả phí

## Lưu ý bảo mật

⚠️ **QUAN TRỌNG**:

- KHÔNG commit file `.env` lên Git
- KHÔNG share API Key công khai
- File `.gitignore` đã có `.env` để bảo vệ

## Troubleshooting

### Lỗi "VietQR API chưa được cấu hình"

→ Chưa set environment variables. Xem lại Bước 3.

### Lỗi "API Error: 401"

→ Client ID hoặc API Key sai. Kiểm tra lại Dashboard.

### Lỗi "API Error: 429"

→ Vượt quá giới hạn 1,000 requests/tháng. Chờ tháng sau hoặc upgrade.

### Lỗi "Không tìm thấy thông tin tài khoản"

→ Số tài khoản không tồn tại hoặc ngân hàng chưa hỗ trợ.

## Liên hệ hỗ trợ

- Website: https://vietqr.io/
- Email: support@vietqr.io
- Docs: https://vietqr.io/docs
