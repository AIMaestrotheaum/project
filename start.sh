#!/bin/bash

# FarmConnect Quick Start Script

echo "🌾 FarmConnect - Smart Agritech Marketplace"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found"

# Check if Flask is installed
if ! python3 -c "import flask" &> /dev/null
then
    echo "📦 Installing Flask..."
    pip install -r requirements.txt
else
    echo "✅ Flask already installed"
fi

echo ""
echo "🚀 Starting FarmConnect..."
echo ""
echo "Access the application at:"
echo "  → http://localhost:5000/"
echo ""
echo "Available pages:"
echo "  → http://localhost:5000/scan      (AI Scanner)"
echo "  → http://localhost:5000/market    (Marketplace)"
echo "  → http://localhost:5000/doctor    (Crop Doctor)"
echo "  → http://localhost:5000/dashboard (Dashboard)"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run the application
python3 app.py
