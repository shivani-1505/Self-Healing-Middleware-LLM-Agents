# Setup Guide: Self-Healing Agent with Chaos API & UI

## Prerequisites

1. **Python 3.8+** installed
2. **ToolBench** repository cloned (required for the bridge)
3. **API Keys** (optional, for full functionality):
   - RapidAPI key (already in code: `e7a99ca89dmsh61cc5372b52aa01p10bec7jsn98b92f9fccba`)
   - Anthropic API key (for Claude integration in `compare_claude.py`)

## Installation Steps

### 1. Install All Dependencies

```bash
# Install all required packages
pip install -r requirements.txt
```

This installs:
- `fastapi` & `uvicorn` - For the Chaos API server
- `scipy` & `numpy` - For the Hungarian algorithm (SBSA engine)
- `sentence-transformers` - For semantic key matching
- `scikit-learn` - ML utilities
- `requests` - HTTP client
- `streamlit` - Web UI framework
- `litellm` - LLM integration layer
- `anthropic` - Claude API client
- `pytest` - Testing framework
- `python-dotenv` - Environment variable management

### 2. Configure Paths

Update the `TOOLBENCH_PATH` in these files to match your system:

```bash
# Edit these files and change the path:
# /Users/bala/Desktop/ToolBench → YOUR_PATH

# Files to update:
- app.py (line 9)
- run.py (line 6)
- toolbench_bridge.py (line 7)
- compare_claude.py (line 10)
```

### 3. Set Up Environment Variables (Optional)

For Claude integration:

```bash
# Create a .env file
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

## Running the System

### Option 1: Full UI Demo (Recommended)

**Terminal 1 - Start Chaos API:**
```bash
python self_healing_agent/tools/chaos_api.py
```
This starts the mock API on `http://127.0.0.1:8000`

**Terminal 2 - Start Streamlit UI:**
```bash
streamlit run app.py
```
This opens the web interface at `http://localhost:8501`

### Option 2: Test SBSA Engine Directly

```bash
# Test the core SBSA healing logic
python test_sbsa.py
```

### Option 3: Debug Similarity Scores

```bash
# Check semantic similarity between keys
python debug_similarity.py
```

### Option 4: Compare with/without SBSA

```bash
# Requires ANTHROPIC_API_KEY in environment
export ANTHROPIC_API_KEY=your_key_here
python compare_claude.py
```

### Option 5: Run Basic Test

```bash
# Simple test without full ToolBench integration
python run.py
```

## What Each Component Does

### Core Components
- **`self_healing_agent/core/sbsa_engine.py`** - Semantic matching using Hungarian algorithm
- **`self_healing_agent/core/interceptor.py`** - Catches API failures and triggers healing
- **`self_healing_agent/core/discovery.py`** - Fetches live API schemas from ToolBench JSON files

### APIs & UI
- **`self_healing_agent/tools/chaos_api.py`** - Mock API that simulates schema drift
- **`app.py`** - Streamlit web interface for interactive demos
- **`toolbench_bridge.py`** - Adapter that integrates SBSA with ToolBench

### Test Scripts
- **`test_sbsa.py`** - Standalone test of SBSA healing
- **`debug_similarity.py`** - Shows semantic similarity scores
- **`compare_claude.py`** - A/B test with Claude (SBSA on vs off)
- **`run.py`** - Basic integration test

## Troubleshooting

### "ModuleNotFoundError: No module named 'X'"
```bash
pip install -r requirements.txt
```

### "ToolBench not found"
Update the `TOOLBENCH_PATH` variable in the files listed in step 2.

### Chaos API not responding
Make sure it's running on port 8000:
```bash
python self_healing_agent/tools/chaos_api.py
```

### Streamlit won't start
```bash
pip install streamlit
streamlit run app.py
```

## Quick Test

After installation, verify everything works:

```bash
# Terminal 1
python self_healing_agent/tools/chaos_api.py

# Terminal 2 (in a new terminal)
python test_sbsa.py
```

You should see the SBSA engine successfully mapping keys like:
- `location` → `geo_identifier`
- `unit` → `temp_scale`
