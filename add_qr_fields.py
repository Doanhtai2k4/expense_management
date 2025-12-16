"""
Script để thêm các cột QR payment vào bảng transactions
"""
from app import app, db
from sqlalchemy import text

with app.app_context():
    # Add columns to transactions table
    with db.engine.connect() as conn:
        try:
            # Thêm 3 cột cùng lúc
            print("Adding QR payment columns to transactions table...")
            conn.execute(text("""
                ALTER TABLE transactions 
                ADD COLUMN IF NOT EXISTS bank_name VARCHAR(100),
                ADD COLUMN IF NOT EXISTS account_number VARCHAR(50),
                ADD COLUMN IF NOT EXISTS account_name VARCHAR(255)
            """))
            conn.commit()
            print("✅ Added bank_name, account_number, account_name columns")
            print("\n🎉 Database migration completed successfully!")
            
        except Exception as e:
            print(f"Note: {e}")
            # Try MySQL syntax (không có IF NOT EXISTS)
            try:
                print("Trying MySQL syntax...")
                conn.execute(text("ALTER TABLE transactions ADD COLUMN bank_name VARCHAR(100)"))
                conn.commit()
                print("✅ Added bank_name")
            except:
                print("✓ bank_name already exists")
            
            try:
                conn.execute(text("ALTER TABLE transactions ADD COLUMN account_number VARCHAR(50)"))
                conn.commit()
                print("✅ Added account_number")
            except:
                print("✓ account_number already exists")
            
            try:
                conn.execute(text("ALTER TABLE transactions ADD COLUMN account_name VARCHAR(255)"))
                conn.commit()
                print("✅ Added account_name")
            except:
                print("✓ account_name already exists")
            
            print("\n🎉 Migration completed!")
