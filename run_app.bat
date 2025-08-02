@echo off
echo ========================================
echo    Skin Disease Detection AI
echo ========================================
echo.
echo Starting the application...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://python.org/downloads
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    echo After installing Python, run this batch file again.
    pause
    exit /b 1
)

echo Python found! Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo.
echo Dependencies installed successfully!
echo.
echo Starting the web application...
echo.
echo ========================================
echo    IMPORTANT INFORMATION
echo ========================================
echo This AI system is for EDUCATIONAL purposes only
echo It should NOT replace professional medical advice
echo Always consult a healthcare professional for proper diagnosis
echo ========================================
echo.
echo The application will open in your browser at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the application
echo.

python app.py

pause 