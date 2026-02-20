#!/bin/bash

echo "🚀 Starting Self-Healing Agent System"
echo "======================================"
echo ""

# Check if data directory exists in project root
if [ ! -d "data/toolenv/tools/Weather" ]; then
    echo "❌ Error: Data directory not found"
    echo ""
    echo "Expected location: ./data/toolenv/tools/Weather"
    echo ""
    echo "Please:"
    echo "1. Download the data folder"
    echo "2. Place it in the project root directory"
    echo "3. Ensure the structure is: data/toolenv/tools/Weather/"
    echo ""
    exit 1
fi

# Check if weather_api_167.json exists
if [ ! -f "data/toolenv/tools/Weather/weather_api_167.json" ]; then
    echo "❌ Error: weather_api_167.json not found"
    echo "Expected: data/toolenv/tools/Weather/weather_api_167.json"
    exit 1
fi

echo "✅ Data directory found"
echo ""

# Start Chaos API in background
echo "🌪️  Starting Chaos API on port 8000..."
python self_healing_agent/tools/chaos_api.py &
CHAOS_PID=$!

# Wait for Chaos API to start
sleep 2

# Check if Chaos API is running
if ps -p $CHAOS_PID > /dev/null; then
    echo "✅ Chaos API started (PID: $CHAOS_PID)"
else
    echo "❌ Failed to start Chaos API"
    exit 1
fi

echo ""
echo "🎨 Starting Streamlit UI..."
echo "   The UI will open in your browser automatically"
echo ""
echo "To stop the system:"
echo "   Press Ctrl+C in this terminal"
echo ""

# Trap Ctrl+C to kill both processes
trap "echo ''; echo '🛑 Stopping services...'; kill $CHAOS_PID 2>/dev/null; exit" INT

# Start Streamlit (this will block)
streamlit run app.py

# Cleanup if streamlit exits normally
kill $CHAOS_PID 2>/dev/null
