#!/bin/bash

# Script setup môi trường development

echo "🚀 Setting up Expense Manager Development Environment..."
echo ""

# Kiểm tra Python
echo "✓ Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    exit 1
fi
python3 --version

# Tạo virtual environment
echo ""
echo "✓ Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo ""
echo "✓ Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install dependencies
echo ""
echo "✓ Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Copy .env file
echo ""
echo "✓ Setting up environment variables..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "📝 Please edit .env file with your database credentials"
fi

# Create uploads directory
echo ""
echo "✓ Creating directories..."
mkdir -p static/uploads
echo "" > static/uploads/.gitkeep

# Setup database
echo ""
echo "✓ Setting up database..."
read -p "Do you want to initialize the database now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python init_db.py
fi

echo ""
echo "="*60
echo "✅ Setup completed successfully!"
echo "="*60
echo ""
echo "Next steps:"
echo "1. Edit .env file with your database credentials"
echo "2. Run: python app.py"
echo "3. Open: http://localhost:5000"
echo ""
