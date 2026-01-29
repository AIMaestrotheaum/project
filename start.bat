@echo off
echo 🌾 FarmConnect - Smart Agritech Marketplace
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo ✅ Python found

REM Check if Flask is installed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing Flask...
    pip install -r requirements.txt
) else (
    echo ✅ Flask already installed
)

echo.
echo 🚀 Starting FarmConnect...
echo.
echo Access the application at:
echo   → http://localhost:5000/
echo.
echo Available pages:
echo   → http://localhost:5000/scan      (AI Scanner)
echo   → http://localhost:5000/market    (Marketplace)
echo   → http://localhost:5000/doctor    (Crop Doctor)
echo   → http://localhost:5000/dashboard (Dashboard)
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run the application
python app.py
pause
