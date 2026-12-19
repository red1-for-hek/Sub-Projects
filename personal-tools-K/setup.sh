#!/bin/bash

# Setup script for Personal Android Device Manager
# This script installs ADB and other prerequisites

set -e

echo "════════════════════════════════════════════════════════════"
echo "Personal Android Device Manager - Setup Script(by redoyanul)"
echo "════════════════════════════════════════════════════════════"
echo ""

# Check Python version
echo "📋 Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    echo "✓ Python $PYTHON_VERSION found"
else
    echo "❌ Python 3 not found. Please install Python 3.9 or higher."
    exit 1
fi

# Check if ADB is already installed
echo ""
echo "📋 Checking for ADB..."
if command -v adb &> /dev/null; then
    ADB_VERSION=$(adb version | head -n1)
    echo "✓ ADB already installed: $ADB_VERSION"
else
    echo "⚠️  ADB not found. Installing..."
    
    # Detect OS and install ADB
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "🐧 Detected Linux - Installing via apt-get..."
        sudo apt-get update
        sudo apt-get install -y android-tools-adb android-tools-fastboot
        echo "✓ ADB installed successfully"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        echo "🍎 Detected macOS"
        if command -v brew &> /dev/null; then
            echo "Installing via Homebrew..."
            brew install android-platform-tools
            echo "✓ ADB installed successfully"
        else
            echo "❌ Homebrew not found. Please install Homebrew first:"
            echo "   /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
            exit 1
        fi
    else
        echo "❌ Unsupported OS. Please install ADB manually:"
        echo "   https://developer.android.com/studio/releases/platform-tools"
        exit 1
    fi
fi

# Verify ADB installation
echo ""
echo "📋 Verifying ADB installation..."
if adb version &> /dev/null; then
    echo "✓ ADB is working correctly"
else
    echo "❌ ADB installation failed. Please install manually."
    exit 1
fi

# Install Python dependencies
echo ""
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt
echo "✓ Python dependencies installed"

# Check for scrcpy (optional)
echo ""
echo "📋 Checking for scrcpy (optional, for screen mirroring)..."
if command -v scrcpy &> /dev/null; then
    echo "✓ scrcpy found"
else
    echo "⚠️  scrcpy not found (optional)"
    read -p "Install scrcpy now? [y/N] " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        if [[ "$OSTYPE" == "linux-gnu"* ]]; then
            sudo apt-get install -y scrcpy
            echo "✓ scrcpy installed"
        elif [[ "$OSTYPE" == "darwin"* ]]; then
            brew install scrcpy
            echo "✓ scrcpy installed"
        fi
    else
        echo "⏩ Skipping scrcpy installation"
        echo "   You can install it later: sudo apt-get install scrcpy"
    fi
fi

# Final instructions
echo ""
echo "═══════════════════════════════════════════════════════"
echo "✅ Setup Complete!"
echo "═══════════════════════════════════════════════════════"
echo ""
echo "Next steps:"
echo "  1. Connect your Android device via USB"
echo "  2. Enable Developer Options on your device:"
echo "     Settings → About Phone → Tap 'Build Number' 7 times"
echo "  3. Enable USB Debugging:"
echo "     Settings → Developer Options → USB Debugging"
echo "  4. Run the tool:"
echo "     python3 main.py"
echo ""
echo "⚠️  IMPORTANT: Only use this tool on devices you own!"
echo ""
