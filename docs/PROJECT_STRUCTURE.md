# Project Structure

```
WepAppQuanLyChiTieu/
│
├── 📁 .github/
│   └── workflows/
│       └── ci-cd.yml          # GitHub Actions CI/CD pipeline
│
├── 📁 database/
│   └── schema.sql             # MySQL database schema
│
├── 📁 docs/
│   ├── API.md                 # API documentation
│   ├── DEPLOYMENT.md          # Deployment guide for Render
│   ├── MYSQL_SETUP.md         # MySQL installation & setup
│   └── USER_GUIDE.md          # User manual
│
├── 📁 static/
│   └── uploads/
│       └── .gitkeep           # User uploaded files (receipts, avatars)
│
├── 📁 templates/
│   ├── base.html              # Base template with navbar & layout
│   ├── index.html             # Landing page
│   ├── login.html             # Login page
│   ├── register.html          # Registration page
│   ├── dashboard.html         # Main dashboard with charts
│   ├── transactions.html      # Transaction management
│   ├── qr_payment.html        # QR code payment interface
│   └── categories.html        # Category management
│
├── 📄 .env.example            # Environment variables template
├── 📄 .gitignore              # Git ignore rules
├── 📄 app.py                  # Main Flask application
├── 📄 config.py               # Configuration settings
├── 📄 docker-compose.yml      # Docker Compose configuration
├── 📄 Dockerfile              # Docker image definition
├── 📄 init_db.py              # Database initialization script
├── 📄 models.py               # SQLAlchemy database models
├── 📄 QUICKSTART.md           # Quick start guide
├── 📄 README.md               # Project overview
├── 📄 render.yaml             # Render platform configuration
├── 📄 requirements.txt        # Python dependencies
├── 📄 setup.bat               # Windows setup script
├── 📄 setup.sh                # Linux/Mac setup script
└── 📄 test_app.py             # Unit tests
```

## 📂 Directory Details

### Root Files

#### app.py

Main Flask application file containing:

- Flask app initialization
- Route definitions
- Authentication logic
- Transaction management
- QR code generation/scanning
- Analytics API endpoints

**Key routes:**

- `/` - Landing page
- `/login`, `/register`, `/logout` - Authentication
- `/dashboard` - Main dashboard
- `/transactions` - Transaction management
- `/qr-payment` - QR payment interface
- `/categories` - Category management
- `/api/analytics/overview` - Analytics data

#### models.py

SQLAlchemy database models:

- `User` - User accounts
- `Category` - Income/expense categories
- `Transaction` - Financial transactions
- `Budget` - Budget planning (future feature)

#### config.py

Configuration classes:

- `DevelopmentConfig` - Local development settings
- `ProductionConfig` - Production settings
- `TestingConfig` - Testing configuration

#### requirements.txt

Python dependencies:

- Flask & extensions
- MySQL drivers
- Data processing (Pandas, NumPy)
- QR code libraries
- Testing tools

### Database

#### schema.sql

Complete MySQL database schema with:

- Table definitions
- Indexes for performance
- Foreign key constraints
- Default values

### Templates

#### base.html

Base template featuring:

- Navigation bar
- Flash message display
- Responsive layout
- Common CSS/JS includes
- Beautiful gradient design

#### dashboard.html

Dashboard with:

- Statistics cards (income, expense, balance)
- Monthly trend chart (Chart.js)
- Category breakdown pie chart
- Recent transactions list

#### transactions.html

Transaction management:

- Paginated transaction list
- Add transaction modal
- Delete functionality
- Category filtering

#### qr_payment.html

QR payment features:

- Generate QR codes
- Scan QR with camera
- Quick payment buttons
- Payment confirmation

### Docker

#### Dockerfile

Multi-stage build:

- Python 3.11 slim base
- System dependencies
- Python packages
- Gunicorn WSGI server

#### docker-compose.yml

Services:

- `mysql` - MySQL 8.0 database
- `webapp` - Flask application
- Networks and volumes

### CI/CD

#### .github/workflows/ci-cd.yml

Automated pipeline:

1. **Test** - Run unit tests
2. **Build** - Build Docker image
3. **Deploy** - Deploy to Render

### Documentation

#### README.md

Project overview:

- Features
- Technologies
- Installation guide
- Usage examples

#### QUICKSTART.md

Get started in 3 minutes:

- Quick setup commands
- Common issues
- Tips

#### docs/DEPLOYMENT.md

Complete deployment guide:

- Render setup
- Environment variables
- Database configuration
- Troubleshooting

#### docs/API.md

API documentation:

- Endpoint descriptions
- Request/response formats
- Data models
- Examples

#### docs/USER_GUIDE.md

End-user manual:

- How to use features
- Screenshots
- Tips & tricks

#### docs/MYSQL_SETUP.md

MySQL installation:

- Windows/Linux/Mac guides
- Docker setup
- Configuration
- Troubleshooting

### Scripts

#### init_db.py

Database initialization:

- Create all tables
- Generate sample data
- Create demo user
- Populate categories

#### setup.bat / setup.sh

Automated setup:

- Create virtual environment
- Install dependencies
- Configure environment
- Initialize database

#### test_app.py

Unit tests:

- Authentication tests
- Transaction tests
- Category tests
- API tests

## 🔄 Application Flow

### 1. User Registration

```
User → register.html → POST /register → Create User → Redirect to login
```

### 2. User Login

```
User → login.html → POST /login → Authenticate → Dashboard
```

### 3. View Dashboard

```
Dashboard → Load stats → Fetch analytics API → Render charts
```

### 4. Add Transaction

```
Transactions page → Modal form → POST /transaction/add → Save to DB → Update balance
```

### 5. QR Payment

```
QR Payment → Generate QR → Display code → OR Scan QR → Confirm payment → Add transaction
```

## 🗄️ Database Schema

### users

```
id, username, email, password_hash, full_name, phone, avatar, balance, created_at, updated_at
```

### categories

```
id, user_id, name, type (income/expense), icon, color, created_at
```

### transactions

```
id, user_id, category_id, type, amount, description, transaction_date, payment_method, qr_code, receipt_image, location, created_at, updated_at
```

### budgets

```
id, user_id, category_id, amount, period, start_date, end_date, created_at
```

## 🎨 Frontend Stack

### CSS Framework

- **Bootstrap 5** - Responsive layout
- Custom gradient design
- Card-based UI
- Smooth animations

### JavaScript Libraries

- **Chart.js** - Data visualization
- **HTML5-QRCode** - QR scanner
- Vanilla JS for interactions

### Icons

- **Font Awesome 6** - Icon library
- Emoji icons for categories

## 🔧 Backend Stack

### Framework

- **Flask 3.0** - Web framework
- **SQLAlchemy** - ORM
- **Flask-Login** - Authentication
- **Flask-Bcrypt** - Password hashing

### Data Processing

- **Pandas** - Data analysis
- **NumPy** - Numerical computing

### QR Code

- **qrcode** - QR generation
- **pyzbar** - QR decoding
- **OpenCV** - Image processing

## 🚀 Deployment

### Local Development

```
1. Install dependencies
2. Configure .env
3. Initialize database
4. Run app.py
```

### Docker

```
1. docker-compose up
2. Access via localhost:5000
```

### Production (Render)

```
1. Push to GitHub
2. Connect to Render
3. Configure environment
4. Auto-deploy on push
```

## 🧪 Testing

### Unit Tests

```bash
pytest test_app.py -v
```

### Coverage

```bash
pytest --cov=. --cov-report=html
```

## 📊 Features Checklist

- ✅ User authentication
- ✅ Transaction management
- ✅ Category management
- ✅ Dashboard with charts
- ✅ QR code payment
- ✅ Responsive design
- ✅ Docker support
- ✅ CI/CD pipeline
- ✅ Cloud deployment
- ⏳ Budget planning (planned)
- ⏳ Receipt upload (planned)
- ⏳ Export to Excel (planned)
- ⏳ Email notifications (planned)

## 🔐 Security Features

- Password hashing with Bcrypt
- CSRF protection
- SQL injection prevention (SQLAlchemy)
- XSS protection
- Secure session management
- Environment variable for secrets

## 📱 Mobile Support

- Responsive design
- Touch-friendly interface
- Camera access for QR scanning
- Mobile-optimized forms
- Progressive Web App ready

## 🌐 Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## 📈 Performance

- Database indexing
- Query optimization
- Pagination for large datasets
- Lazy loading
- Asset minification (production)
- CDN for static assets

## 🔮 Future Enhancements

1. **Budget Management**

   - Set monthly budgets
   - Alerts when exceeding
   - Visual progress bars

2. **Receipt Upload**

   - OCR text extraction
   - Auto-fill transaction details
   - Cloud storage integration

3. **Export Features**

   - Export to Excel/CSV
   - PDF reports
   - Tax-ready documents

4. **Notifications**

   - Email alerts
   - Browser notifications
   - Daily summaries

5. **Multi-currency**

   - Support multiple currencies
   - Exchange rate conversion
   - Currency trends

6. **Shared Accounts**

   - Family expense tracking
   - Split bills
   - Permissions management

7. **AI Features**
   - Smart categorization
   - Spending predictions
   - Financial advice

---

**Keep building! 🚀**
