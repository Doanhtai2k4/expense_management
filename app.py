from werkzeug.utils import secure_filename
import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, send_file
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_migrate import Migrate
from config import config
from models import db, bcrypt, User, Transaction, Category, Budget
from datetime import datetime, timedelta
import qrcode
from io import BytesIO
import base64
import pandas as pd
import numpy as np

app = Flask(__name__)
app.config.from_object(config[os.environ.get('FLASK_ENV', 'development')])

# Initialize extensions
db.init_app(app)
bcrypt.init_app(app)
migrate = Migrate(app, db)

# Login Manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Vui lòng đăng nhập để truy cập trang này.'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ==================== AUTH ROUTES ====================

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        data = request.form
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('full_name')
        
        if User.query.filter_by(username=username).first():
            flash('Tên đăng nhập đã tồn tại!', 'danger')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email đã được sử dụng!', 'danger')
            return redirect(url_for('register'))
        
        user = User(username=username, email=email, full_name=full_name)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        # Tạo categories mặc định
        default_categories = [
            {'name': 'Lương', 'type': 'income', 'icon': '💼', 'color': '#27ae60'},
            {'name': 'Thưởng', 'type': 'income', 'icon': '🎁', 'color': '#2ecc71'},
            {'name': 'Đầu tư', 'type': 'income', 'icon': '📈', 'color': '#1abc9c'},
            {'name': 'Ăn uống', 'type': 'expense', 'icon': '🍔', 'color': '#e74c3c'},
            {'name': 'Di chuyển', 'type': 'expense', 'icon': '🚗', 'color': '#3498db'},
            {'name': 'Mua sắm', 'type': 'expense', 'icon': '🛍️', 'color': '#9b59b6'},
            {'name': 'Giải trí', 'type': 'expense', 'icon': '🎮', 'color': '#f39c12'},
            {'name': 'Học tập', 'type': 'expense', 'icon': '📚', 'color': '#34495e'},
            {'name': 'Y tế', 'type': 'expense', 'icon': '🏥', 'color': '#e67e22'},
            {'name': 'Khác', 'type': 'expense', 'icon': '📝', 'color': '#95a5a6'}
        ]
        
        for cat in default_categories:
            category = Category(user_id=user.id, **cat)
            db.session.add(category)
        
        db.session.commit()
        
        flash('Đăng ký thành công! Vui lòng đăng nhập.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user, remember=True)
            next_page = request.args.get('next')
            flash(f'Chào mừng trở lại, {user.full_name or user.username}!', 'success')
            return redirect(next_page if next_page else url_for('dashboard'))
        else:
            flash('Tên đăng nhập hoặc mật khẩu không đúng!', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Đã đăng xuất thành công!', 'info')
    return redirect(url_for('index'))

# ==================== DASHBOARD ====================

@app.route('/dashboard')
@login_required
def dashboard():
    # Thống kê tổng quan
    today = datetime.now()
    start_of_month = today.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    
    # Tổng thu/chi tháng này
    monthly_income = db.session.query(db.func.sum(Transaction.amount))\
        .filter(Transaction.user_id == current_user.id,
                Transaction.type == 'income',
                Transaction.transaction_date >= start_of_month).scalar() or 0
    
    monthly_expense = db.session.query(db.func.sum(Transaction.amount))\
        .filter(Transaction.user_id == current_user.id,
                Transaction.type == 'expense',
                Transaction.transaction_date >= start_of_month).scalar() or 0
    
    # Giao dịch gần đây gioi han 6
    recent_transactions = Transaction.query.filter_by(user_id=current_user.id)\
        .order_by(Transaction.transaction_date.desc()).limit(6).all()
    
    return render_template('dashboard.html',
                          monthly_income=float(monthly_income),
                          monthly_expense=float(monthly_expense),
                          balance=float(current_user.balance),
                          recent_transactions=recent_transactions)

# ==================== TRANSACTIONS ====================

@app.route('/transactions')
@login_required
def transactions():
    page = request.args.get('page', 1, type=int)
    # phân trang giao dịch
    per_page = 7
    
    transactions_pagination = Transaction.query.filter_by(user_id=current_user.id)\
        .order_by(Transaction.transaction_date.desc())\
        .paginate(page=page, per_page=per_page, error_out=False)


    categories = Category.query.filter_by(user_id=current_user.id).all()
    return render_template('transactions.html', 
                          transactions=transactions_pagination,
                          categories=categories)

@app.route('/transaction/add', methods=['POST'])
@login_required
def add_transaction():
    data = request.form
    
    from decimal import Decimal
    # Đảm bảo amount là Decimal
    raw_amount = data.get('amount')
    if isinstance(raw_amount, str):
        raw_amount = raw_amount.replace('.', '').replace(',', '')
    amount = Decimal(raw_amount)

    # Lấy thời gian nhập từ input datetime-local (giờ local user)
    transaction_date_str = data.get('transaction_date')
    if transaction_date_str:
        transaction_date = datetime.strptime(transaction_date_str, '%Y-%m-%dT%H:%M')
    else:
        transaction_date = datetime.now()
    transaction = Transaction(
        user_id=current_user.id,
        category_id=data.get('category_id'),
        type=data.get('type'),
        amount=amount,
        description=data.get('description'),
        transaction_date=transaction_date,
        payment_method=data.get('payment_method', 'cash'),
        # QR Payment info (nếu có)
        bank_name=data.get('bank_name'),
        account_number=data.get('account_number'),
        account_name=data.get('account_name')
    )

    # Cập nhật balance
    if transaction.type == 'income':
        current_user.balance += amount
    else:
        current_user.balance -= amount

    db.session.add(transaction)
    db.session.commit()
    
    flash('Thêm giao dịch thành công!', 'success')
    return redirect(url_for('transactions'))

@app.route('/transaction/delete/<int:id>', methods=['POST'])
@login_required
def delete_transaction(id):
    transaction = Transaction.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    
    # Hoàn trả balance
    if transaction.type == 'income':
        current_user.balance -= transaction.amount
    else:
        current_user.balance += transaction.amount
    
    db.session.delete(transaction)
    db.session.commit()
    
    flash('Xóa giao dịch thành công!', 'success')
    return redirect(url_for('transactions'))

# ==================== QR CODE ====================

@app.route('/qr-payment')
@login_required
def qr_payment():
    categories = Category.query.filter_by(user_id=current_user.id, type='expense').all()
    return render_template('qr_payment.html', categories=categories)

@app.route('/generate-qr', methods=['POST'])
@login_required
def generate_qr():
    data = request.json
    amount = data.get('amount')
    description = data.get('description', '')
    
    # Tạo QR data (định dạng VietQR)
    qr_data = f"PAYMENT|{current_user.id}|{amount}|{description}"
    
    # Generate QR Code
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(qr_data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to base64
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return jsonify({'qr_code': f'data:image/png;base64,{img_str}'})

@app.route('/scan-qr', methods=['POST'])
@login_required
def scan_qr():
    # Xử lý QR code từ camera
    # Trong production, sử dụng pyzbar để decode QR từ image
    data = request.json
    qr_data = data.get('qr_data', '')
    
    # Parse QR data
    parts = qr_data.split('|')
    if len(parts) >= 3 and parts[0] == 'PAYMENT':
        amount = float(parts[2])
        description = parts[3] if len(parts) > 3 else ''
        
        return jsonify({
            'success': True,
            'amount': amount,
            'description': description
        })
    
    return jsonify({'success': False, 'message': 'QR code không hợp lệ'})

# ==================== ANALYTICS ====================

@app.route('/api/analytics/overview')
@login_required
def analytics_overview():
    # Lấy dữ liệu 12 tháng gần nhất
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    transactions = Transaction.query.filter(
        Transaction.user_id == current_user.id,
        Transaction.transaction_date >= start_date
    ).all()
    
    # Convert to DataFrame
    df = pd.DataFrame([{
        'date': t.transaction_date,
        'amount': float(t.amount),
        'type': t.type,
        'category': t.category.name if t.category else 'Khác'
    } for t in transactions])
    
    if df.empty:
        return jsonify({
            'monthly_trend': [],
            'category_breakdown': [],
            'income_expense_ratio': {'income': 0, 'expense': 0}
        })
    
    # Group by month (fix: ensure date is datetime)
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.to_period('M')
    monthly = df.groupby(['month', 'type'])['amount'].sum().unstack(fill_value=0)
    
    # Tạo đủ 12 tháng gần nhất (kể cả khi không có giao dịch)
    from pandas.tseries.offsets import MonthEnd
    now = pd.Timestamp.now().to_period('M')
    months = [(now - i).strftime('%Y-%m') for i in reversed(range(12))]
    monthly_trend = []
    for m in months:
        period = pd.Period(m)
        income = float(monthly.loc[period]['income']) if period in monthly.index and 'income' in monthly.columns else 0
        expense = float(monthly.loc[period]['expense']) if period in monthly.index and 'expense' in monthly.columns else 0
        monthly_trend.append({
            'month': m,
            'income': income,
            'expense': expense
        })
    
    # Category breakdown
    category_data = df[df['type'] == 'expense'].groupby('category')['amount'].sum()
    category_breakdown = [
        {'category': cat, 'amount': float(amt)}
        for cat, amt in category_data.items()
    ]
    
    # Income/Expense ratio
    total_income = float(df[df['type'] == 'income']['amount'].sum())
    total_expense = float(df[df['type'] == 'expense']['amount'].sum())
    
    return jsonify({
        'monthly_trend': monthly_trend,
        'category_breakdown': category_breakdown,
        'income_expense_ratio': {
            'income': total_income,
            'expense': total_expense
        }
    })

# ==================== CATEGORIES ====================

@app.route('/categories')
@login_required
def categories():
    cats = Category.query.filter_by(user_id=current_user.id).all()
    return render_template('categories.html', categories=cats)

@app.route('/category/add', methods=['POST'])
@login_required
def add_category():
    data = request.form
    category = Category(
        user_id=current_user.id,
        name=data.get('name'),
        type=data.get('type'),
        icon=data.get('icon', '💰'),
        color=data.get('color', '#3498db')
    )
    db.session.add(category)
    db.session.commit()
    flash('Thêm danh mục thành công!', 'success')
    return redirect(url_for('categories'))

# ==================== PROFILE ====================

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        phone = request.form.get('phone')
        avatar_file = request.files.get('avatar')

        if full_name:
            current_user.full_name = full_name
        if phone:
            current_user.phone = phone

        # Xử lý upload avatar
        if avatar_file and avatar_file.filename:
            filename = secure_filename(avatar_file.filename)
            avatar_path = os.path.join(app.static_folder, 'avatars', filename)
            avatar_file.save(avatar_path)
            current_user.avatar = filename

        db.session.commit()
        flash('Cập nhật hồ sơ thành công!', 'success')
        return redirect(url_for('profile'))

    return render_template('profile.html')

# ==================== CHANGE PASSWORD ====================

@app.route('/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    if request.method == 'POST':
        current_password = request.form.get('current_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')

        if not current_user.check_password(current_password):
            flash('Mật khẩu hiện tại không đúng!', 'danger')
            return redirect(url_for('change_password'))
        if new_password != confirm_password:
            flash('Mật khẩu mới không khớp!', 'danger')
            return redirect(url_for('change_password'))
        if len(new_password) < 6:
            flash('Mật khẩu mới phải có ít nhất 6 ký tự!', 'danger')
            return redirect(url_for('change_password'))

        current_user.set_password(new_password)
        db.session.commit()
        flash('Đổi mật khẩu thành công!', 'success')
        return redirect(url_for('profile'))

    return render_template('change_password.html')

# ==================== DATABASE INIT ====================

@app.cli.command()
def init_db():
    """Initialize the database."""
    db.create_all()
    print('Database initialized!')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
