# Create Windows installation batch script
batch_script = '''@echo off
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
call venv\\Scripts\\activate.bat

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
echo   3. Or manually: venv\\Scripts\\activate.bat then python main.py
echo.
echo For troubleshooting, see README.md
echo.
pause
'''

# Save batch script
with open('install_windows.bat', 'w', encoding='utf-8') as f:
    f.write(batch_script)

# Create runner scripts
run_basic_script = '''@echo off
echo Starting Speech-to-Text Caption Platform (Basic Version)...
call venv\\Scripts\\activate.bat
python main.py
pause
'''

run_advanced_script = '''@echo off  
echo Starting Speech-to-Text Caption Platform (Advanced Version)...
call venv\\Scripts\\activate.bat
python advanced_main.py
pause
'''

with open('run_basic.bat', 'w', encoding='utf-8') as f:
    f.write(run_basic_script)

with open('run_advanced.bat', 'w', encoding='utf-8') as f:
    f.write(run_advanced_script)

# Create a shell script for Linux/Mac
shell_script = '''#!/bin/bash
echo ""
echo "=================================================="
echo "  Speech-to-Text Caption Platform Installer"
echo "  Linux/macOS Installation Script"
echo "=================================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3.7+ using your package manager"
    exit 1
fi

echo "[INFO] Python installation detected"
python3 --version

# Install system dependencies on Linux
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "[INFO] Installing Linux dependencies..."
    if command -v apt-get &> /dev/null; then
        sudo apt-get update
        sudo apt-get install -y python3-dev portaudio19-dev python3-tk
    elif command -v yum &> /dev/null; then
        sudo yum install -y python3-devel portaudio-devel tkinter
    else
        echo "[WARNING] Unknown package manager. You may need to install dependencies manually."
    fi
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "[INFO] Installing macOS dependencies..."
    if command -v brew &> /dev/null; then
        brew install portaudio
    else
        echo "[WARNING] Homebrew not found. Please install PortAudio manually."
    fi
fi

# Create virtual environment
echo ""
echo "[INFO] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "[INFO] Virtual environment already exists"
else
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to create virtual environment"
        exit 1
    fi
    echo "[SUCCESS] Virtual environment created"
fi

# Activate virtual environment and install dependencies
echo ""
echo "[INFO] Installing dependencies..."
source venv/bin/activate

# Upgrade pip
echo "[INFO] Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "[INFO] Installing core dependencies..."
pip install speechrecognition==3.10.0
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install speechrecognition"
    exit 1
fi

pip install pyaudio
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install PyAudio"
    echo "Please install PortAudio development libraries first"
    exit 1
fi

pip install googletrans==4.0.0rc1
if [ $? -ne 0 ]; then
    echo "[WARNING] Google Translate installation failed. Trying alternative..."
    pip install googletrans==3.1.0a0
fi

echo ""
echo "=================================================="
echo "  Installation completed successfully!"
echo "=================================================="
echo ""
echo "To run the application:"
echo "  1. source venv/bin/activate"
echo "  2. python main.py (Basic version)"
echo "  3. python advanced_main.py (Advanced version)"
echo ""
echo "Or use the provided runner scripts:"
echo "  ./run_basic.sh or ./run_advanced.sh"
echo ""
echo "For troubleshooting, see README.md"
echo ""
'''

with open('install_linux_mac.sh', 'w', encoding='utf-8') as f:
    f.write(shell_script)

# Create runner scripts for Linux/Mac
run_basic_sh = '''#!/bin/bash
echo "Starting Speech-to-Text Caption Platform (Basic Version)..."
source venv/bin/activate
python main.py
'''

run_advanced_sh = '''#!/bin/bash
echo "Starting Speech-to-Text Caption Platform (Advanced Version)..."  
source venv/bin/activate
python advanced_main.py
'''

with open('run_basic.sh', 'w', encoding='utf-8') as f:
    f.write(run_basic_sh)

with open('run_advanced.sh', 'w', encoding='utf-8') as f:
    f.write(run_advanced_sh)

print("✅ All installation and runner scripts created successfully!")
print("\nCreated files:")
print("- install_windows.bat (Windows installer)")
print("- install_linux_mac.sh (Linux/Mac installer)")
print("- run_basic.bat / run_basic.sh (Basic version runners)")
print("- run_advanced.bat / run_advanced.sh (Advanced version runners)")

print("\n🎉 Complete package created! Files ready for download.")