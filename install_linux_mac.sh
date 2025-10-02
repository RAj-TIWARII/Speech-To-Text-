#!/bin/bash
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
