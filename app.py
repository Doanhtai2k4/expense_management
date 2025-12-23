from werkzeug.utils import secure_filename
import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, send_file
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_migrate import Migrate
from config import config
from models import db, bcrypt, User, Transaction, Category, Budget, SavingJar, SavingJarTransaction
from decimal import Decimal
from datetime import datetime, timedelta
import qrcode
from io import BytesIO
import base64
import pandas as pd
import numpy as np
import matplotlib

# Dùng backend không cần display để render biểu đồ server-side
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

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
                          recent_transactions=recent_transactions,
                          timedelta=timedelta)

# ==================== SAVING JARS (HŨ CHI TIÊU) ====================

@app.route('/saving-jars')
@login_required
def saving_jars():
    jars_active = SavingJar.query.filter_by(user_id=current_user.id, status='active', cancelled=False).order_by(SavingJar.created_at.desc()).all()
    jars_completed = SavingJar.query.filter_by(user_id=current_user.id, status='completed', cancelled=False).order_by(SavingJar.created_at.desc()).all()
    jars_cancelled = SavingJar.query.filter_by(user_id=current_user.id, status='cancelled', cancelled=True).order_by(SavingJar.created_at.desc()).all()
    return render_template('saving_jars.html', jars_active=jars_active, jars_completed=jars_completed, jars_cancelled=jars_cancelled)

# Xoá/hủy hũ chi tiêu
@app.route('/saving-jar/<int:jar_id>/cancel', methods=['POST'])
@login_required
def cancel_saving_jar(jar_id):
    jar = SavingJar.query.filter_by(id=jar_id, user_id=current_user.id).first_or_404()
    if jar.status == 'cancelled':
        flash('Hũ đã bị huỷ trước đó.', 'warning')
        return redirect(url_for('saving_jars'))
    if jar.current_amount > 0:
        flash('Bạn cần rút hết tiền trong hũ trước khi huỷ!', 'danger')
        return redirect(url_for('saving_jars'))
    jar.status = 'cancelled'
    jar.cancelled = True
    # Lưu lịch sử huỷ
    from datetime import datetime, timedelta
    now_vn = datetime.utcnow() + timedelta(hours=7)
    sjt = SavingJarTransaction(jar_id=jar.id, user_id=current_user.id, type='cancel', amount=0, note='Huỷ hũ chi tiêu', created_at=now_vn)
    db.session.add(sjt)
    db.session.commit()
    flash('Đã huỷ hũ chi tiêu.', 'info')
    return redirect(url_for('saving_jars'))

@app.route('/saving-jar/add', methods=['GET', 'POST'])
@login_required
def add_saving_jar():
    if request.method == 'POST':
        name = request.form.get('name')
        target_amount = request.form.get('target_amount')
        description = request.form.get('description')
        icon = request.form.get('icon') or '🏦'
        color = request.form.get('color') or '#2ecc71'
        if not name or not target_amount:
            flash('Tên hũ và số tiền mục tiêu là bắt buộc.', 'danger')
            return redirect(url_for('add_saving_jar'))
        jar = SavingJar(user_id=current_user.id, name=name, target_amount=target_amount, description=description, icon=icon, color=color)
        db.session.add(jar)
        db.session.commit()
        flash('Tạo hũ chi tiêu thành công!', 'success')
        return redirect(url_for('saving_jars'))
    return render_template('add_saving_jar.html')


# Nạp tiền vào hũ (GET: hiển thị form, POST: xử lý nạp)
@app.route('/saving-jar/<int:jar_id>/deposit', methods=['GET', 'POST'])
@login_required
def deposit_saving_jar(jar_id):
    jar = SavingJar.query.filter_by(id=jar_id, user_id=current_user.id).first_or_404()
    max_deposit = jar.target_amount - jar.current_amount
    if request.method == 'POST':
        amount = request.form.get('amount')
        note = request.form.get('note')
        try:
            amount = Decimal(amount)
            if amount <= 0 or amount > max_deposit:
                raise ValueError
        except:
            flash(f'Số tiền nạp không hợp lệ. Tối đa có thể nạp: {max_deposit}', 'danger')
            return redirect(url_for('deposit_saving_jar', jar_id=jar.id))
        if current_user.balance is None or amount > current_user.balance:
            flash('Số dư tài khoản không đủ để nạp số tiền này.', 'danger')
            return redirect(url_for('deposit_saving_jar', jar_id=jar.id))
        jar.current_amount += amount
        current_user.balance -= amount
        # Lưu lịch sử giao dịch hũ
        from datetime import datetime, timedelta
        now_vn = datetime.utcnow() + timedelta(hours=7)
        sjt = SavingJarTransaction(jar_id=jar.id, user_id=current_user.id, type='deposit', amount=amount, note=note, created_at=now_vn)
        db.session.add(sjt)
        # Thêm vào bảng giao dịch chung
        from models import Transaction
        t = Transaction(user_id=current_user.id, category_id=None, type='expense', amount=amount, description=f'Nạp vào hũ: {jar.name}', payment_method='balance', transaction_date=now_vn)
        db.session.add(t)
        # Cập nhật trạng thái nếu đạt mục tiêu
        if jar.current_amount >= jar.target_amount:
            jar.status = 'completed'
        db.session.commit()
        flash('Nạp tiền vào hũ thành công!', 'success')
        return redirect(url_for('saving_jars'))
    # GET: hiển thị form
    return render_template('deposit_saving_jar.html', jar=jar, max_deposit=max_deposit, balance=current_user.balance)


# Rút tiền khỏi hũ (GET: hiển thị form, POST: xử lý rút)
@app.route('/saving-jar/<int:jar_id>/withdraw', methods=['GET', 'POST'])
@login_required
def withdraw_saving_jar(jar_id):
    jar = SavingJar.query.filter_by(id=jar_id, user_id=current_user.id).first_or_404()
    if request.method == 'POST':
        amount = request.form.get('amount')
        note = request.form.get('note')
        try:
            amount = Decimal(amount)
            if amount <= 0 or amount > jar.current_amount:
                raise ValueError
        except:
            flash('Số tiền rút không hợp lệ.', 'danger')
            return redirect(url_for('withdraw_saving_jar', jar_id=jar.id))
        jar.current_amount -= amount
        current_user.balance += amount
        # Lưu lịch sử giao dịch hũ
        from datetime import datetime, timedelta
        now_vn = datetime.utcnow() + timedelta(hours=7)
        sjt = SavingJarTransaction(jar_id=jar.id, user_id=current_user.id, type='withdraw', amount=amount, note=note, created_at=now_vn)
        db.session.add(sjt)
        # Ghi nhận hoàn tiền hũ: giảm chi tiêu tháng (ghi expense âm)
        from models import Transaction
        refund = Transaction(
            user_id=current_user.id,
            category_id=None,
            type='expense',
            amount=-amount,  # âm để bù chi tiêu đã ghi lúc nạp
            description=f'Hoàn hũ: {jar.name}',
            payment_method='saving_jar',
            transaction_date=now_vn
        )
        db.session.add(refund)
        # Nếu hũ đã completed mà rút thì chuyển lại active
        if jar.status == 'completed' and jar.current_amount < jar.target_amount:
            jar.status = 'active'
        db.session.commit()
        flash('Rút tiền khỏi hũ thành công!', 'success')
        return redirect(url_for('saving_jars'))
    # GET: hiển thị form
    return render_template('withdraw_saving_jar.html', jar=jar, balance=current_user.balance)

# ==================== TRANSACTIONS ====================

@app.route('/transactions')
@login_required
def transactions():
    page = request.args.get('page', 1, type=int)
    # phân trang giao dịch
    per_page = 7
    
    from_date = request.args.get('from_date')
    to_date = request.args.get('to_date')
    query = Transaction.query.filter_by(user_id=current_user.id)
    if from_date:
        query = query.filter(Transaction.transaction_date >= datetime.strptime(from_date, '%Y-%m-%d'))
    if to_date:
        # Đến cuối ngày
        end_dt = datetime.strptime(to_date, '%Y-%m-%d') + timedelta(days=1)
        query = query.filter(Transaction.transaction_date < end_dt)
    transactions_pagination = query.order_by(Transaction.transaction_date.desc())\
        .paginate(page=page, per_page=per_page, error_out=False)

    # Top 5 giao dịch lớn nhất
    top_transactions = Transaction.query.filter_by(user_id=current_user.id)\
        .order_by(Transaction.amount.desc())\
        .limit(5).all()

    categories = Category.query.filter_by(user_id=current_user.id).all()
    return render_template('transactions.html', 
                          transactions=transactions_pagination,
                          categories=categories,
                          top_transactions=top_transactions,
                          timedelta=timedelta)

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

    transaction = Transaction(
        user_id=current_user.id,
        category_id=data.get('category_id'),
        type=data.get('type'),
        amount=amount,
        description=data.get('description'),
        transaction_date=datetime.strptime(data.get('transaction_date'), '%Y-%m-%dT%H:%M'),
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


@app.route('/api/analytics/overview-mpl.png')
@login_required
def analytics_overview_mpl():
    """Render biểu đồ dashboard bằng Matplotlib và trả về PNG."""
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)

    transactions = Transaction.query.filter(
        Transaction.user_id == current_user.id,
        Transaction.transaction_date >= start_date
    ).all()

    # Chuẩn bị figure
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), gridspec_kw={'width_ratios': [3, 2]})

    if not transactions:
        # Không có dữ liệu: hiển thị thông báo
        fig.text(0.5, 0.5, 'Chưa có dữ liệu giao dịch', ha='center', va='center', fontsize=14)
    else:
        df = pd.DataFrame([{
            'date': t.transaction_date,
            'amount': float(t.amount),
            'type': t.type,
            'category': t.category.name if t.category else 'Khác'
        } for t in transactions])

        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')
        monthly = df.groupby(['month', 'type'])['amount'].sum().unstack(fill_value=0)

        now = pd.Timestamp.now().to_period('M')
        months = [(now - i).strftime('%Y-%m') for i in reversed(range(12))]

        income_series = []
        expense_series = []
        for m in months:
            period = pd.Period(m)
            income_series.append(float(monthly.loc[period]['income']) if period in monthly.index and 'income' in monthly.columns else 0)
            expense_series.append(float(monthly.loc[period]['expense']) if period in monthly.index and 'expense' in monthly.columns else 0)

        ax_line = axes[0]
        ax_line.plot(months, income_series, label='Thu nhập', color='#10b981', marker='o')
        ax_line.plot(months, expense_series, label='Chi tiêu', color='#ef4444', marker='o')
        ax_line.set_title('Xu hướng thu/chi 12 tháng', fontsize=11)
        ax_line.set_ylabel('Số tiền (₫)')
        ax_line.ticklabel_format(style='plain', axis='y')
        currency_fmt = mtick.FuncFormatter(lambda x, pos: f"{int(x):,} ₫")
        ax_line.yaxis.set_major_formatter(currency_fmt)
        ax_line.tick_params(axis='x', rotation=45)
        ax_line.grid(alpha=0.2)
        ax_line.legend()

        # Biểu đồ tròn theo danh mục chi tiêu
        ax_pie = axes[1]
        expense_df = df[df['type'] == 'expense']
        if expense_df.empty:
            ax_pie.text(0.5, 0.5, 'Chưa có chi tiêu', ha='center', va='center')
        else:
            category_sum = expense_df.groupby('category')['amount'].sum().sort_values(ascending=False)
            wedges, texts = ax_pie.pie(
                category_sum.values,
                labels=None,
                autopct=None,  # bỏ % trên biểu đồ
                startangle=90
            )
            total_amt = category_sum.sum()
            legend_labels = [
                f"{cat}: {amt/total_amt:.0%} ({int(amt):,} ₫)"
                for cat, amt in category_sum.items()
            ]
            ax_pie.legend(
                wedges,
                legend_labels,
                title="Danh mục",
                loc='upper center',
                bbox_to_anchor=(0.5, -0.12),
                ncol=2,
                fontsize=8
            )
            ax_pie.set_title('Chi tiêu theo danh mục', fontsize=11)

    # Thêm khoảng trống đáy để legend không đè lên pie
    plt.subplots_adjust(bottom=0.22)
    fig.tight_layout()
    buf = BytesIO()
    fig.savefig(buf, format='png', dpi=120, bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype='image/png')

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

# ========== LỊCH SỬ GIAO DỊCH HŨ CHI TIÊU ==========
@app.route('/saving-jar/<int:jar_id>/history')
@login_required
def saving_jar_history(jar_id):
    jar = SavingJar.query.filter_by(id=jar_id, user_id=current_user.id).first_or_404()
    transactions = SavingJarTransaction.query.filter_by(jar_id=jar.id).order_by(SavingJarTransaction.created_at.desc()).all()
    return render_template('saving_jar_history.html', jar=jar, transactions=transactions)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
