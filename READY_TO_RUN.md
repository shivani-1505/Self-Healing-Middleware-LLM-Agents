# ✅ System Ready to Run!

## Everything is Configured

All dependencies are installed and paths are configured for your system:
- ToolBench path: `/Users/bshivn/ToolBench`
- Data path: `/Users/bshivn/Downloads/data`
- Weather API JSON: `weather_api_167.json` ✓

## Quick Start (Easiest Way)

```bash
cd /Users/bshivn/Self-Healing-Middleware-LLM-Agents
./START.sh
```

This single command will:
1. Start the Chaos API on port 8000
2. Start the Streamlit UI (opens in browser automatically)
3. Handle cleanup when you press Ctrl+C

## Manual Start (Two Terminals)

If you prefer to run them separately:

**Terminal 1 - Chaos API:**
```bash
cd /Users/bshivn/Self-Healing-Middleware-LLM-Agents
python self_healing_agent/tools/chaos_api.py
```

**Terminal 2 - Streamlit UI:**
```bash
cd /Users/bshivn/Self-Healing-Middleware-LLM-Agents
streamlit run app.py
```

## What to Try

Once the UI opens in your browser:

1. **Basic Weather Query**
   - Type: "What's the weather in London?"
   - Watch the SBSA middleware heal the schema mismatch

2. **Toggle SBSA Protection**
   - Use the sidebar toggle to turn SBSA on/off
   - See how requests fail without healing

3. **Try Different Cities**
   - "Weather in Paris"
   - "Temperature in Tokyo"
   - "Forecast for New York"

4. **View Query History**
   - Previous queries appear in the sidebar
   - Click to re-run them

## System Architecture

```
User Input
    ↓
Streamlit UI (app.py)
    ↓
HealedToolEnv (toolbench_bridge.py)
    ↓
ReliabilityInterceptor (core/interceptor.py)
    ↓
SBSAEngine (core/sbsa_engine.py)
    ├─ Semantic Matching (sentence-transformers)
    └─ Hungarian Algorithm (scipy)
    ↓
API Call (with healed parameters)
```

## What's Happening Behind the Scenes

1. **Agent Intent**: Claude thinks the parameter is `city_name` (outdated)
2. **API Reality**: The actual API expects `place` (current schema)
3. **SBSA Healing**: 
   - Detects the 400 error
   - Loads ground truth from `weather_api_167.json`
   - Computes semantic similarity: `city_name` ≈ `place`
   - Rewrites the request with correct parameter
   - Retries successfully

## Test Scripts

Run these to test individual components:

```bash
# Test SBSA engine directly
python test_sbsa.py

# Debug similarity scores
python debug_similarity.py

# Test ToolBench integration
python run.py
```

## Stopping the System

If using `START.sh`:
- Press `Ctrl+C` in the terminal

If running manually:
- Press `Ctrl+C` in both terminal windows

## Troubleshooting

### Port 8000 already in use
```bash
lsof -ti:8000 | xargs kill -9
```

### UI won't load
- Check that both services are running
- Visit `http://localhost:8501` manually

### Import errors
```bash
pip install -r requirements.txt
```

## Key Files

- `app.py` - Streamlit UI
- `toolbench_bridge.py` - ToolBench integration
- `self_healing_agent/core/sbsa_engine.py` - Semantic matching engine
- `self_healing_agent/core/interceptor.py` - Request interceptor
- `self_healing_agent/tools/chaos_api.py` - Mock API with schema drift
- `data/toolenv/tools/Weather/weather_api_167.json` - API schema

## Success Indicators

When everything is working, you'll see:

**Terminal 1 (Chaos API):**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

**Terminal 2 (Streamlit):**
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

**Browser UI:**
- Weather card with temperature and conditions
- SBSA trace showing the healing process
- Agent thought bubbles showing the mismatch

Enjoy exploring the self-healing middleware! 🎉
