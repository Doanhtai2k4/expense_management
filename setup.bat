@echo off
REM Script setup môi trường development cho Windows

echo =====================================================
echo    Setting up Expense Manager Development Environment
echo =====================================================
echo.

REM Kiểm tra Python
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo Python is not installed!
    pause
    exit /b 1
)
echo.

REM Tạo virtual environment
echo Creating virtual environment...
python -m venv venv
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.

REM Copy .env file
echo Setting up environment variables...
if not exist .env (
    copy .env.example .env
    echo Please edit .env file with your database credentials
)
echo.

REM Create directories
echo Creating directories...
if not exist static\uploads mkdir static\uploads
type nul > static\uploads\.gitkeep
echo.

REM Setup database
echo Setting up database...
set /p SETUP_DB="Do you want to initialize the database now? (y/n): "
if /i "%SETUP_DB%"=="y" (
    python init_db.py
)
echo.

echo =====================================================
echo           Setup completed successfully!
echo =====================================================
echo.
echo Next steps:
echo 1. Edit .env file with your database credentials
echo 2. Run: python app.py
echo 3. Open: http://localhost:5000
echo.
pause
