# API Documentation

## Authentication

### Register User

```http
POST /register
Content-Type: application/x-www-form-urlencoded

username=johndoe&email=john@example.com&password=secret&full_name=John Doe
```

**Response:**

```
Redirect to /login
```

### Login

```http
POST /login
Content-Type: application/x-www-form-urlencoded

username=johndoe&password=secret
```

**Response:**

```
Redirect to /dashboard
```

### Logout

```http
GET /logout
```

**Response:**

```
Redirect to /
```

## Transactions

### Get All Transactions

```http
GET /transactions?page=1
Authorization: Required (logged in)
```

**Response:**

```html
HTML page with transactions list
```

### Add Transaction

```http
POST /transaction/add
Authorization: Required
Content-Type: application/x-www-form-urlencoded

type=expense&category_id=1&amount=50000&description=Lunch&transaction_date=2024-01-15T12:00&payment_method=cash
```

**Parameters:**

- `type` (string): "income" or "expense"
- `category_id` (integer): Category ID
- `amount` (decimal): Transaction amount
- `description` (string): Description
- `transaction_date` (datetime): ISO format
- `payment_method` (string): "cash", "bank_transfer", "credit_card", "ewallet", "qr_code"

**Response:**

```
Redirect to /transactions
```

### Delete Transaction

```http
POST /transaction/delete/<id>
Authorization: Required
```

**Response:**

```
Redirect to /transactions
```

## Categories

### Get All Categories

```http
GET /categories
Authorization: Required
```

**Response:**

```html
HTML page with categories list
```

### Add Category

```http
POST /category/add
Authorization: Required
Content-Type: application/x-www-form-urlencoded

name=Coffee&type=expense&icon=☕&color=#e74c3c
```

**Parameters:**

- `name` (string): Category name
- `type` (string): "income" or "expense"
- `icon` (string): Emoji icon
- `color` (string): Hex color code

**Response:**

```
Redirect to /categories
```

## QR Payment

### Generate QR Code

```http
POST /generate-qr
Authorization: Required
Content-Type: application/json

{
  "amount": 100000,
  "description": "Payment for lunch"
}
```

**Response:**

```json
{
  "qr_code": "data:image/png;base64,iVBORw0KG..."
}
```

### Scan QR Code

```http
POST /scan-qr
Authorization: Required
Content-Type: application/json

{
  "qr_data": "PAYMENT|123|100000|Lunch payment"
}
```

**Response:**

```json
{
  "success": true,
  "amount": 100000,
  "description": "Lunch payment"
}
```

## Analytics

### Get Overview Analytics

```http
GET /api/analytics/overview
Authorization: Required
```

**Response:**

```json
{
  "monthly_trend": [
    {
      "month": "2024-01",
      "income": 15000000,
      "expense": 8000000
    }
  ],
  "category_breakdown": [
    {
      "category": "Food",
      "amount": 2000000
    }
  ],
  "income_expense_ratio": {
    "income": 45000000,
    "expense": 24000000
  }
}
```

## Dashboard

### Get Dashboard

```http
GET /dashboard
Authorization: Required
```

**Response:**

```html
HTML page with dashboard data
```

## Data Models

### User

```json
{
  "id": 1,
  "username": "johndoe",
  "email": "john@example.com",
  "full_name": "John Doe",
  "phone": "0123456789",
  "avatar": "default-avatar.png",
  "balance": 5000000,
  "created_at": "2024-01-01T00:00:00"
}
```

### Category

```json
{
  "id": 1,
  "name": "Food",
  "type": "expense",
  "icon": "🍔",
  "color": "#e74c3c"
}
```

### Transaction

```json
{
  "id": 1,
  "user_id": 1,
  "category_id": 1,
  "category": {
    "id": 1,
    "name": "Food",
    "type": "expense",
    "icon": "🍔",
    "color": "#e74c3c"
  },
  "type": "expense",
  "amount": 50000,
  "description": "Lunch",
  "transaction_date": "2024-01-15T12:00:00",
  "payment_method": "cash",
  "qr_code": null,
  "receipt_image": null,
  "location": null,
  "created_at": "2024-01-15T12:00:00"
}
```

### Budget

```json
{
  "id": 1,
  "category": {
    "id": 1,
    "name": "Food",
    "type": "expense"
  },
  "amount": 3000000,
  "period": "monthly",
  "start_date": "2024-01-01T00:00:00",
  "end_date": "2024-01-31T23:59:59"
}
```

## Error Responses

### 401 Unauthorized

```json
{
  "error": "Unauthorized",
  "message": "Please login to access this resource"
}
```

### 404 Not Found

```json
{
  "error": "Not Found",
  "message": "Resource not found"
}
```

### 500 Internal Server Error

```json
{
  "error": "Internal Server Error",
  "message": "An error occurred processing your request"
}
```

## Rate Limiting

- No rate limiting in development
- Production: 100 requests per minute per IP

## Pagination

List endpoints support pagination:

- `page`: Page number (default: 1)
- `per_page`: Items per page (default: 20, max: 100)

Example:

```
/transactions?page=2&per_page=50
```

## Date Formats

All dates use ISO 8601 format:

- Date: `YYYY-MM-DD`
- DateTime: `YYYY-MM-DDTHH:MM:SS`
- DateTime with timezone: `YYYY-MM-DDTHH:MM:SS+07:00`

## Currency

All amounts are in VND (Vietnamese Dong), stored as DECIMAL(15,2)

## File Uploads

Maximum file size: 16MB
Allowed formats: PNG, JPG, JPEG, GIF
