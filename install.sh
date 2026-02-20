#!/bin/bash

echo "🚀 Installing Self-Healing Agent Dependencies..."
echo ""

# Install all dependencies
echo "📦 Installing Python packages..."
pip install -r requirements.txt

echo ""
echo "✅ Installation complete!"
echo ""
echo "Next steps:"
echo "1. Update TOOLBENCH_PATH in these files:"
echo "   - app.py (line 9)"
echo "   - run.py (line 6)"
echo "   - compare_claude.py (line 10)"
echo ""
echo "2. Start the Chaos API:"
echo "   python self_healing_agent/tools/chaos_api.py"
echo ""
echo "3. Start the UI (in another terminal):"
echo "   streamlit run app.py"
