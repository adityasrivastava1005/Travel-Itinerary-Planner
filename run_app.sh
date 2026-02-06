#!/bin/bash

echo "🚀 Travel Planner - Easy Setup"
echo "================================"

echo ""
echo "📦 Installing required packages..."
python3 -m pip install flask networkx matplotlib

echo ""
echo "🎯 Starting the app..."
echo ""
echo "🌐 Open your browser and go to: http://localhost:5000"
echo ""
echo "💡 Press Ctrl+C to stop the app when you're done"
echo ""

python3 app.py
