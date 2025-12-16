"""
Unit tests cho Expense Manager
"""
import pytest
from app import app, db
from models import User, Category, Transaction
from datetime import datetime

@pytest.fixture
def client():
    """Test client fixture"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()

@pytest.fixture
def auth_client(client):
    """Authenticated test client"""
    # Create test user
    with app.app_context():
        user = User(username='testuser', email='test@example.com', full_name='Test User')
        user.set_password('testpass')
        db.session.add(user)
        db.session.commit()
    
    # Login
    client.post('/login', data={
        'username': 'testuser',
        'password': 'testpass'
    })
    
    return client

class TestAuth:
    """Test authentication"""
    
    def test_register(self, client):
        """Test user registration"""
        response = client.post('/register', data={
            'username': 'newuser',
            'email': 'new@example.com',
            'password': 'password123',
            'full_name': 'New User'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        with app.app_context():
            user = User.query.filter_by(username='newuser').first()
            assert user is not None
            assert user.email == 'new@example.com'
    
    def test_login(self, client):
        """Test user login"""
        # Create user
        with app.app_context():
            user = User(username='testuser', email='test@example.com')
            user.set_password('testpass')
            db.session.add(user)
            db.session.commit()
        
        # Login
        response = client.post('/login', data={
            'username': 'testuser',
            'password': 'testpass'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert b'Dashboard' in response.data or b'dashboard' in response.data.lower()
    
    def test_logout(self, auth_client):
        """Test user logout"""
        response = auth_client.get('/logout', follow_redirects=True)
        assert response.status_code == 200

class TestTransactions:
    """Test transaction management"""
    
    def test_add_transaction(self, auth_client):
        """Test adding a transaction"""
        with app.app_context():
            user = User.query.filter_by(username='testuser').first()
            category = Category(user_id=user.id, name='Food', type='expense', icon='🍔')
            db.session.add(category)
            db.session.commit()
            category_id = category.id
        
        response = auth_client.post('/transaction/add', data={
            'type': 'expense',
            'category_id': category_id,
            'amount': 50000,
            'description': 'Lunch',
            'transaction_date': datetime.now().strftime('%Y-%m-%dT%H:%M'),
            'payment_method': 'cash'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        
        with app.app_context():
            transaction = Transaction.query.first()
            assert transaction is not None
            assert transaction.amount == 50000
            assert transaction.description == 'Lunch'
    
    def test_view_transactions(self, auth_client):
        """Test viewing transactions"""
        response = auth_client.get('/transactions')
        assert response.status_code == 200

class TestCategories:
    """Test category management"""
    
    def test_add_category(self, auth_client):
        """Test adding a category"""
        response = auth_client.post('/category/add', data={
            'name': 'Transportation',
            'type': 'expense',
            'icon': '🚗',
            'color': '#3498db'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        
        with app.app_context():
            category = Category.query.filter_by(name='Transportation').first()
            assert category is not None
            assert category.type == 'expense'
    
    def test_view_categories(self, auth_client):
        """Test viewing categories"""
        response = auth_client.get('/categories')
        assert response.status_code == 200

class TestDashboard:
    """Test dashboard"""
    
    def test_dashboard_access(self, auth_client):
        """Test accessing dashboard"""
        response = auth_client.get('/dashboard')
        assert response.status_code == 200
    
    def test_analytics_api(self, auth_client):
        """Test analytics API"""
        response = auth_client.get('/api/analytics/overview')
        assert response.status_code == 200
        data = response.get_json()
        assert 'monthly_trend' in data
        assert 'category_breakdown' in data

class TestQRPayment:
    """Test QR payment features"""
    
    def test_qr_payment_page(self, auth_client):
        """Test QR payment page"""
        response = auth_client.get('/qr-payment')
        assert response.status_code == 200
    
    def test_generate_qr(self, auth_client):
        """Test QR code generation"""
        response = auth_client.post('/generate-qr',
            json={'amount': 100000, 'description': 'Test payment'},
            content_type='application/json'
        )
        assert response.status_code == 200
        data = response.get_json()
        assert 'qr_code' in data

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
