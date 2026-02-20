# 🚀 Quick Start Guide

## ✅ All Dependencies Installed!

All required dependencies have been installed and paths have been configured for your system.

## Running the System

### Option 1: Full Demo with UI (Recommended)

Open **two terminal windows**:

**Terminal 1 - Start the Chaos API:**
```bash
cd /Users/bshivn/Self-Healing-Middleware-LLM-Agents
python self_healing_agent/tools/chaos_api.py
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://127.0.0.1:8000
```

**Terminal 2 - Start the Streamlit UI:**
```bash
cd /Users/bshivn/Self-Healing-Middleware-LLM-Agents
streamlit run app.py
```

The UI will open automatically in your browser at `http://localhost:8501`

### Option 2: Test SBSA Engine Directly

```bash
python test_sbsa.py
```

This will:
1. Test the SBSA semantic matching engine
2. Show how keys like `location` → `geo_identifier` are mapped
3. Demonstrate healing with the Chaos API

### Option 3: Debug Similarity Scores

```bash
python debug_similarity.py
```

Shows the actual semantic similarity scores between different parameter names.

### Option 4: Run Basic Integration Test

```bash
python run.py
```

Tests the ToolBench integration without the UI.

### Option 5: Compare with Claude (Requires API Key)

```bash
export ANTHROPIC_API_KEY=your_key_here
python compare_claude.py
```

Runs A/B test showing SBSA on vs off with Claude.

## What to Try in the UI

Once the UI is running:

1. **Weather Query**: "What's the weather in London?"
   - Watch the agent use outdated parameter `city_name`
   - See SBSA heal it to `place` automatically

2. **Toggle SBSA**: Use the sidebar to turn SBSA on/off
   - With SBSA OFF: See the API reject the request
   - With SBSA ON: See the healing process work

3. **View History**: Click previous queries in the sidebar to re-run them

## Architecture

```
User Query
    ↓
Streamlit UI (app.py)
    ↓
HealedToolEnv (toolbench_bridge.py)
    ↓
ReliabilityInterceptor (core/interceptor.py)
    ↓
SBSAEngine (core/sbsa_engine.py) ← Semantic matching with Hungarian algorithm
    ↓
Chaos API (tools/chaos_api.py) ← Simulates schema drift
```

## Troubleshooting

### Port 8000 already in use
```bash
# Find and kill the process
lsof -ti:8000 | xargs kill -9
```

### Streamlit won't start
```bash
# Make sure it's installed
pip install streamlit

# Try running with explicit python
python -m streamlit run app.py
```

### Import errors
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### ToolBench path issues
The paths have been updated to `/Users/bshivn/ToolBench`. If you moved ToolBench, update these files:
- `app.py` (line 9)
- `run.py` (line 6)
- `toolbench_bridge.py` (line 7)
- `compare_claude.py` (line 10)

## Testing the System

### Quick Verification

```bash
# Test 1: Check imports work
python -c "from toolbench_bridge import HealedToolEnv; print('✅ Imports OK')"

# Test 2: Check SBSA engine
python -c "from self_healing_agent.core.sbsa_engine import SBSAEngine; e = SBSAEngine(); print('✅ SBSA Engine OK')"

# Test 3: Run full test
python test_sbsa.py
```

## Key Features Demonstrated

1. **Semantic Schema Alignment (SBSA)**
   - Uses sentence-transformers for semantic matching
   - Hungarian algorithm for optimal key mapping
   - Deterministic, no LLM calls needed

2. **Chaos API**
   - Simulates real-world API drift
   - Rejects outdated parameter names
   - Forces the middleware to heal requests

3. **Visual Debugging**
   - See agent thoughts (what it thinks the API wants)
   - See SBSA healing process (how it fixes the mismatch)
   - See final results (successful API call)

## Next Steps

- Try different cities in the weather queries
- Toggle SBSA on/off to see the difference
- Check the terminal running chaos_api.py to see rejected/accepted requests
- Modify `chaos_api.py` to simulate different types of drift
