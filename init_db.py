"""
Script khởi tạo database và tạo dữ liệu mẫu
"""
from app import app, db
from models import User, Category, Transaction
from datetime import datetime, timedelta
import random

def init_database():
    """Khởi tạo database"""
    with app.app_context():
        # Tạo tất cả bảng
        db.create_all()
        print("✅ Database initialized successfully!")

def create_sample_data():
    """Tạo dữ liệu mẫu"""
    with app.app_context():
        # Kiểm tra user đã tồn tại
        existing_user = User.query.filter_by(username='demo').first()
        if existing_user:
            print("⚠️ Sample data already exists!")
            return
        
        # Tạo user demo
        demo_user = User(
            username='demo',
            email='demo@example.com',
            full_name='Demo User',
            phone='0123456789',
            balance=5000000
        )
        demo_user.set_password('demo123')
        db.session.add(demo_user)
        db.session.commit()
        
        print("✅ Created demo user (username: demo, password: demo123)")
        
        # Tạo categories
        categories_data = [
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
        
        categories = []
        for cat_data in categories_data:
            category = Category(user_id=demo_user.id, **cat_data)
            db.session.add(category)
            categories.append(category)
        
        db.session.commit()
        print(f"✅ Created {len(categories)} categories")
        
        # Tạo transactions mẫu (3 tháng gần nhất)
        income_cats = [c for c in categories if c.type == 'income']
        expense_cats = [c for c in categories if c.type == 'expense']
        
        transactions = []
        today = datetime.now()
        
        # Thu nhập hàng tháng
        for month in range(3):
            date = today - timedelta(days=30 * month)
            # Lương
            transaction = Transaction(
                user_id=demo_user.id,
                category_id=income_cats[0].id,
                type='income',
                amount=15000000,
                description='Lương tháng ' + date.strftime('%m/%Y'),
                transaction_date=date.replace(day=1),
                payment_method='bank_transfer'
            )
            transactions.append(transaction)
        
        # Chi tiêu ngẫu nhiên
        expense_descriptions = {
            'Ăn uống': ['Ăn sáng', 'Ăn trưa', 'Ăn tối', 'Cafe', 'Trà sữa'],
            'Di chuyển': ['Grab', 'Xăng xe', 'Sửa xe', 'Gửi xe'],
            'Mua sắm': ['Quần áo', 'Giày dép', 'Phụ kiện', 'Đồ gia dụng'],
            'Giải trí': ['Xem phim', 'Karaoke', 'Du lịch', 'Game'],
            'Học tập': ['Sách', 'Khóa học online', 'Văn phòng phẩm'],
            'Y tế': ['Khám bệnh', 'Mua thuốc', 'Vitamin'],
            'Khác': ['Quà tặng', 'Từ thiện', 'Sửa chữa']
        }
        
        for day in range(90):
            date = today - timedelta(days=day)
            # Tạo 2-5 giao dịch mỗi ngày
            num_transactions = random.randint(2, 5)
            
            for _ in range(num_transactions):
                category = random.choice(expense_cats)
                descriptions = expense_descriptions.get(category.name, ['Khác'])
                
                transaction = Transaction(
                    user_id=demo_user.id,
                    category_id=category.id,
                    type='expense',
                    amount=random.randint(10, 500) * 1000,
                    description=random.choice(descriptions),
                    transaction_date=date - timedelta(hours=random.randint(0, 23)),
                    payment_method=random.choice(['cash', 'bank_transfer', 'credit_card', 'ewallet'])
                )
                transactions.append(transaction)
        
        # Thêm tất cả transactions
        for transaction in transactions:
            db.session.add(transaction)
        
        db.session.commit()
        print(f"✅ Created {len(transactions)} sample transactions")
        
        print("\n" + "="*50)
        print("🎉 Sample data created successfully!")
        print("="*50)
        print("\nĐăng nhập với:")
        print("  Username: demo")
        print("  Password: demo123")
        print("\n")

if __name__ == '__main__':
    print("\n🚀 Initializing database...\n")
    init_database()
    
    print("\n📊 Creating sample data...\n")
    create_sample_data()
