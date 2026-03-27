#!/bin/bash

# Stock Price Forecasting AI Agent - Quick Setup Script (macOS/Linux)

echo "========================================"
echo "Stock Price Forecasting AI Agent Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "[1/4] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

echo "[2/4] Activating virtual environment..."
source venv/bin/activate

echo "[3/4] Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo "[4/4] Setup complete!"
echo ""
echo "========================================"
echo "To start the application, run:"
echo "  streamlit run app.py"
echo "========================================"
echo ""
echo "Your app will open at: http://localhost:8501"
echo ""
