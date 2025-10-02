@echo off
echo.
echo =====================================================
echo   Speech-to-Text Caption Platform Installer
echo   Windows Installation Script
echo =====================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    pause
    exit /b 1
)

echo [INFO] Python installation detected
python --version

REM Create virtual environment
echo.
echo [INFO] Creating virtual environment...
if exist venv (
    echo [INFO] Virtual environment already exists
) else (
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [SUCCESS] Virtual environment created
)

REM Activate virtual environment and install dependencies
echo.
echo [INFO] Installing dependencies...
call venv\Scripts\activate.bat

REM Upgrade pip
echo [INFO] Upgrading pip...
python -m pip install --upgrade pip

REM Install core dependencies
echo [INFO] Installing core dependencies...
pip install speechrecognition==3.10.0
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install speechrecognition
    pause
    exit /b 1
)

REM Install PyAudio (tricky on Windows)
echo [INFO] Installing PyAudio...
pip install pyaudio
if %errorlevel% neq 0 (
    echo [WARNING] PyAudio installation failed. Trying alternative method...
    pip install pipwin
    pipwin install pyaudio
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install PyAudio. Please install manually.
        echo Visit: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
        pause
        exit /b 1
    )
)

REM Install remaining dependencies
echo [INFO] Installing Google Translate...
pip install googletrans==4.0.0rc1

echo [INFO] Installing Windows dependencies...
pip install pywin32

echo.
echo =====================================================
echo   Installation completed successfully!
echo =====================================================
echo.
echo To run the application:
echo   1. Double-click run_basic.bat (Basic version)
echo   2. Double-click run_advanced.bat (Advanced version)
echo   3. Or manually: venv\Scripts\activate.bat then python main.py
echo.
echo For troubleshooting, see README.md
echo.
pause
