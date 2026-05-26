#!/bin/bash

echo "🚀 Starting Simple Chat Server..."
echo "📡 Server will run at: http://localhost:5000"
echo "💬 Open browser and go to: http://localhost:5000"
echo ""

# Kích hoạt virtual environment và chạy server
source venv/bin/activate
python simple_server.py
