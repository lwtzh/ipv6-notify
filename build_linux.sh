#!/bin/bash
# Build script for Linux
echo "Building IPv6-Notify for Linux..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python3 is not installed. Please install Python3 first."
    exit 1
fi

# Install dependencies
pip3 install -r requirements.txt

# Install PyInstaller
pip3 install pyinstaller

# Build
pyinstaller --onefile --name ipv6-notify-linux ipv6_notify/__main__.py

echo "Build completed!"
echo "Output: dist/ipv6-notify-linux"
