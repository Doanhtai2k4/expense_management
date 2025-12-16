# Hướng dẫn Sử dụng Expense Manager

## 📖 Mục lục

1. [Bắt đầu](#bắt-đầu)
2. [Đăng ký & Đăng nhập](#đăng-ký--đăng-nhập)
3. [Dashboard](#dashboard)
4. [Quản lý Giao dịch](#quản-lý-giao-dịch)
5. [Thanh toán QR](#thanh-toán-qr)
6. [Danh mục](#danh-mục)
7. [Tips & Tricks](#tips--tricks)

## Bắt đầu

### Truy cập ứng dụng

1. Mở trình duyệt web
2. Truy cập: `http://localhost:5000` (local) hoặc URL deploy của bạn
3. Bạn sẽ thấy trang chủ với giới thiệu về ứng dụng

## Đăng ký & Đăng nhập

### Đăng ký tài khoản mới

1. Click nút **"Đăng ký ngay"** trên trang chủ
2. Điền thông tin:
   - Họ và tên
   - Tên đăng nhập (unique)
   - Email (unique)
   - Mật khẩu (tối thiểu 6 ký tự)
   - Xác nhận mật khẩu
3. Click **"Đăng ký"**
4. Hệ thống tự động tạo 10 danh mục mặc định cho bạn

### Đăng nhập

1. Click **"Đăng nhập"** trên trang chủ
2. Nhập:
   - Tên đăng nhập
   - Mật khẩu
3. Click **"Đăng nhập"**
4. Bạn sẽ được chuyển đến Dashboard

### Tài khoản Demo

Để test nhanh, sử dụng:

- **Username**: `demo`
- **Password**: `demo123`

## Dashboard

Dashboard là trung tâm điều khiển của bạn, hiển thị:

### Thống kê Tổng quan

1. **Thu nhập tháng này** (màu xanh lá)

   - Tổng số tiền thu nhập trong tháng hiện tại

2. **Chi tiêu tháng này** (màu đỏ)

   - Tổng số tiền chi tiêu trong tháng hiện tại

3. **Số dư hiện tại** (màu xanh dương)
   - Số dư tài khoản của bạn

### Biểu đồ Xu hướng

**Biểu đồ đường** (Monthly Trend):

- Hiển thị xu hướng thu/chi trong 12 tháng gần nhất
- Đường xanh lá: Thu nhập
- Đường đỏ: Chi tiêu
- Hover chuột để xem chi tiết

**Biểu đồ tròn** (Category Breakdown):

- Phân tích chi tiêu theo danh mục
- Mỗi màu đại diện cho một danh mục
- Hover để xem phần trăm

### Giao dịch Gần đây

- Hiển thị 10 giao dịch mới nhất
- Thông tin: Danh mục, Mô tả, Số tiền, Ngày giờ
- Click **"Xem tất cả"** để xem toàn bộ

## Quản lý Giao dịch

### Xem danh sách Giao dịch

1. Click **"Giao dịch"** trên menu
2. Xem danh sách tất cả giao dịch
3. Phân trang: 20 giao dịch/trang

### Thêm Giao dịch mới

1. Click nút **"+ Thêm giao dịch"**
2. Chọn **loại giao dịch**:

   - Thu nhập (màu xanh)
   - Chi tiêu (màu đỏ)

3. Điền thông tin:

   - **Danh mục**: Chọn từ danh sách (được filter theo loại)
   - **Số tiền**: Nhập số tiền (VNĐ)
   - **Mô tả**: Mô tả chi tiết giao dịch
   - **Ngày giờ**: Chọn thời gian thực hiện
   - **Phương thức thanh toán**:
     - Tiền mặt
     - Chuyển khoản
     - Thẻ tín dụng
     - Ví điện tử
     - QR Code

4. Click **"Lưu giao dịch"**

### Xóa Giao dịch

1. Tìm giao dịch cần xóa
2. Click biểu tượng **thùng rác** 🗑️
3. Xác nhận xóa
4. Số dư sẽ được cập nhật tự động

### Tìm kiếm & Lọc

- Sử dụng phân trang để xem các giao dịch khác
- Giao dịch được sắp xếp theo thời gian (mới nhất trước)

## Thanh toán QR

### Tạo mã QR thanh toán

1. Click **"Thanh toán QR"** trên menu
2. Tab **"Tạo mã QR thanh toán"**:
   - Nhập số tiền
   - Nhập nội dung (optional)
   - Click **"Tạo mã QR"**
3. Mã QR xuất hiện → có thể:
   - Hiển thị cho người khác quét
   - Click **"Tải xuống"** để lưu ảnh

### Quét mã QR

1. Tab **"Quét mã QR"**:
2. Click **"Bắt đầu quét"**
3. Cho phép truy cập camera
4. Hướng camera vào mã QR
5. Khi quét thành công:
   - Số tiền và nội dung tự động điền
   - Chọn danh mục
   - Click **"Xác nhận thanh toán"**

### Thanh toán Nhanh

- Dùng các nút số tiền có sẵn:
  - 50,000 ₫
  - 100,000 ₫
  - 200,000 ₫
  - 500,000 ₫
- Tự động điền số tiền vào form

## Danh mục

### Xem Danh mục

1. Click **"Danh mục"** trên menu
2. Danh mục được chia thành 2 nhóm:
   - **Thu nhập** (màu xanh)
   - **Chi tiêu** (màu đỏ)

### Danh mục Mặc định

Khi đăng ký, bạn có sẵn:

**Thu nhập:**

- 💼 Lương
- 🎁 Thưởng
- 📈 Đầu tư

**Chi tiêu:**

- 🍔 Ăn uống
- 🚗 Di chuyển
- 🛍️ Mua sắm
- 🎮 Giải trí
- 📚 Học tập
- 🏥 Y tế
- 📝 Khác

### Thêm Danh mục Mới

1. Click **"+ Thêm danh mục"**
2. Chọn loại: Thu nhập / Chi tiêu
3. Điền thông tin:
   - **Tên danh mục**: Ví dụ: "Cafe", "Du lịch"
   - **Icon**: Chọn emoji (☕ 🎮 🏥...)
   - **Màu sắc**: Chọn màu đại diện
4. Click **"Lưu danh mục"**

### Tùy chỉnh Icon

Gợi ý icon phổ biến:

- Ăn uống: 🍕 🍔 🍜 🍱 ☕ 🍺
- Di chuyển: 🚗 🚕 🚌 🚇 ✈️ ⛽
- Mua sắm: 🛍️ 👕 👟 💄 📱
- Giải trí: 🎮 🎬 🎵 🎪 🎨
- Học tập: 📚 ✏️ 🎓 💻
- Y tế: 🏥 💊 💉 🩺

## Tips & Tricks

### 💡 Quản lý Thu Chi Hiệu quả

1. **Ghi chép đều đặn**

   - Thêm giao dịch ngay sau khi phát sinh
   - Dùng QR code cho thanh toán nhanh

2. **Phân loại rõ ràng**

   - Tạo danh mục chi tiết
   - Đặt tên mô tả dễ hiểu

3. **Theo dõi Dashboard**
   - Xem Dashboard hàng ngày
   - Phân tích biểu đồ xu hướng
   - Điều chỉnh chi tiêu khi cần

### ⚡ Shortcuts & Features

**Quick Payment:**

- Dùng số tiền có sẵn để nhanh hơn

**Mobile-friendly:**

- Ứng dụng responsive
- Dùng được trên điện thoại

**QR Payment:**

- Quét QR để thanh toán
- Tạo QR để nhận tiền

### 🔒 Bảo mật

1. **Mật khẩu:**

   - Dùng mật khẩu mạnh
   - Không chia sẻ tài khoản

2. **Đăng xuất:**
   - Đăng xuất khi dùng máy chung
   - Không lưu mật khẩu trên máy công cộng

### 📊 Phân tích Chi tiêu

**Xem xu hướng:**

- Biểu đồ đường: Xu hướng theo thời gian
- Biểu đồ tròn: Chi tiêu theo danh mục

**So sánh:**

- Thu nhập vs Chi tiêu
- Tháng này vs Tháng trước

**Tối ưu:**

- Tìm danh mục chi nhiều nhất
- Lập kế hoạch giảm chi tiêu

### 🎯 Best Practices

1. **Mô tả chi tiết**

   - Ghi rõ nội dung giao dịch
   - Giúp dễ tra cứu sau này

2. **Cập nhật thường xuyên**

   - Không để tồn đọng
   - Ghi chép hàng ngày

3. **Kiểm tra định kỳ**

   - Review Dashboard tuần 1 lần
   - Điều chỉnh kế hoạch chi tiêu

4. **Backup dữ liệu**
   - Export dữ liệu định kỳ
   - Lưu trữ an toàn

## 🆘 Hỗ trợ

### Gặp vấn đề?

1. **Lỗi đăng nhập:**

   - Kiểm tra username/password
   - Reset password nếu quên

2. **Không load được:**

   - Refresh trang (F5)
   - Xóa cache trình duyệt
   - Thử trình duyệt khác

3. **Giao dịch không lưu:**
   - Kiểm tra kết nối internet
   - Đảm bảo điền đủ thông tin
   - Kiểm tra format số tiền

### Liên hệ Support

- Email: support@expensemanager.com
- GitHub Issues: [link to repo]
- Documentation: [link to docs]

---

**Happy expense tracking! 💰📊**
