# Self-Healing Middleware for LLM Agents

A model-agnostic middleware that uses Semantic Bipartite Schema Alignment (SBSA) to automatically heal API schema drift without requiring LLM intervention.

## 🚀 Quick Setup Guide

Follow these steps to get the system running on your machine:

### Step 1: Clone the Repository

```bash
git clone <your-repo-url>
cd Self-Healing-Middleware-LLM-Agents
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

This installs all required packages including:
- FastAPI, Streamlit (UI/API)
- sentence-transformers, scipy (SBSA engine)
- torch, transformers, peft (Deep learning)
- langchain, anthropic, openai (LLM integration)
- And all ToolBench dependencies

### Step 3: Download and Setup Data Folder

The `data` folder contains ToolBench API schemas and is not included in the repo due to size.

**Option A: If you have the data folder:**
```bash
# Place the data folder in the project root
# Your structure should look like:
# Self-Healing-Middleware-LLM-Agents/
# ├── data/
# │   └── toolenv/
# │       └── tools/
# │           └── Weather/
# │               └── weather_api_167.json
# ├── app.py
# ├── toolbench_bridge.py
# └── ...
```

**Option B: Download from source:**
```bash
# Download the ToolBench data
# [Add your download link or instructions here]

# Extract and place in project root
mv /path/to/downloaded/data ./data
```

### Step 4: Verify Data Folder Structure

```bash
# Check that the weather API JSON exists
ls -la data/toolenv/tools/Weather/weather_api_167.json
```

You should see the file. If not, ensure the data folder is in the correct location.

### Step 5: Update ToolBench Path

Update the `TOOLBENCH_PATH` variable in these files to match your ToolBench installation:

**Files to update:**
1. `app.py` (line 9)
2. `run.py` (line 6)
3. `toolbench_bridge.py` (line 7)
4. `compare_claude.py` (line 10)

**Change from:**
```python
TOOLBENCH_PATH = "/Users/bshivn/ToolBench"
```

**To your path:**
```python
TOOLBENCH_PATH = "/your/path/to/ToolBench"
```

**Example:**
```python
# macOS/Linux
TOOLBENCH_PATH = "/Users/yourname/ToolBench"

# Windows
TOOLBENCH_PATH = "C:/Users/yourname/ToolBench"
```

**📖 Need detailed instructions?** See `PATH_CONFIGURATION_GUIDE.md` for exact line numbers, code context, and step-by-step instructions.

### Step 6: Update Data Folder Path (if not in project root)

If you placed the `data` folder somewhere other than the project root, update these files:

**Files to update:**
1. `app.py` - Find `class MockArgs:` and update `tool_root_dir`
2. `run.py` - Find `class MockArgs:` and update `tool_root_dir`

**Change to your data path:**
```python
class MockArgs:
    tool_root_dir = "/your/path/to/data/toolenv/tools/"
```

**If data is in project root (recommended):**
```python
class MockArgs:
    tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")
```

### Step 7: Run the System

**Option A: Automatic Start (Recommended)**
```bash
./START.sh
```

This starts both the Chaos API and Streamlit UI automatically.

**Option B: Manual Start (Two Terminals)**

Terminal 1 - Start Chaos API:
```bash
python self_healing_agent/tools/chaos_api.py
```

Terminal 2 - Start Streamlit UI:
```bash
streamlit run app.py
```

### Step 8: Access the UI

The Streamlit UI will automatically open in your browser at:
```
http://localhost:8501
```

If it doesn't open automatically, visit the URL manually.

---

## 📋 Complete Setup Checklist

Use this checklist to ensure everything is configured:

- [ ] Repository cloned
- [ ] Python dependencies installed (`pip install -r requirements.txt`)
- [ ] Data folder downloaded and placed in project root
- [ ] `weather_api_167.json` exists at `data/toolenv/tools/Weather/weather_api_167.json`
- [ ] ToolBench path updated in 4 files (app.py, run.py, toolbench_bridge.py, compare_claude.py)
- [ ] Data folder path updated (if not in project root)
- [ ] START.sh has execute permissions (`chmod +x START.sh`)
- [ ] System runs without errors

---

## 🔧 Detailed Path Configuration

### Required Paths to Update

| File | Line | Variable | Description |
|------|------|----------|-------------|
| `app.py` | 9 | `TOOLBENCH_PATH` | Path to ToolBench installation |
| `run.py` | 6 | `TOOLBENCH_PATH` | Path to ToolBench installation |
| `toolbench_bridge.py` | 7 | `TOOLBENCH_PATH` | Path to ToolBench installation |
| `compare_claude.py` | 10 | `TOOLBENCH_PATH` | Path to ToolBench installation |
| `app.py` | ~77 | `tool_root_dir` | Path to data/toolenv/tools/ |
| `run.py` | ~16 | `tool_root_dir` | Path to data/toolenv/tools/ |

### Example Configuration

**If your setup is:**
- ToolBench: `/home/user/ToolBench`
- Data folder: `./data` (in project root)

**Update files like this:**

```python
# In app.py, run.py, toolbench_bridge.py, compare_claude.py
TOOLBENCH_PATH = "/home/user/ToolBench"

# In app.py and run.py (MockArgs class)
tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")
```

---

## 🧪 Testing the Setup

### Quick Verification

```bash
# Test 1: Check imports
python -c "from toolbench_bridge import HealedToolEnv; print('✅ Imports OK')"

# Test 2: Check SBSA engine
python -c "from self_healing_agent.core.sbsa_engine import SBSAEngine; e = SBSAEngine(); print('✅ SBSA Engine OK')"

# Test 3: Run full test
python test_sbsa.py
```

### Expected Output

If everything is configured correctly:
- No import errors
- SBSA engine shows semantic mappings (e.g., `location` → `geo_identifier`)
- Chaos API starts on port 8000
- Streamlit UI opens in browser

---

## 🎯 What to Try

Once the UI is running:

1. **Weather Query**: "What's the weather in London?"
   - Watch SBSA heal `city_name` → `place`

2. **Toggle SBSA**: Use sidebar to turn protection on/off
   - See requests fail without healing

3. **Different Cities**: Try Paris, Tokyo, New York

4. **View History**: Click previous queries in sidebar

---

## 🐛 Troubleshooting

### Import Error: "No module named 'toolbench'"
**Solution:** Update `TOOLBENCH_PATH` in the 4 files listed above.

### FileNotFoundError: "weather_api_167.json"
**Solution:** 
1. Ensure data folder is in project root
2. Update `tool_root_dir` in app.py and run.py

### Port 8000 already in use
**Solution:**
```bash
lsof -ti:8000 | xargs kill -9
```

### Missing dependencies
**Solution:**
```bash
pip install -r requirements.txt
```

### START.sh permission denied
**Solution:**
```bash
chmod +x START.sh
```

---

## 📁 Project Structure

```
Self-Healing-Middleware-LLM-Agents/
├── data/                          # ToolBench API schemas (not in repo)
│   └── toolenv/
│       └── tools/
│           └── Weather/
│               └── weather_api_167.json
├── self_healing_agent/
│   ├── core/
│   │   ├── sbsa_engine.py        # Semantic matching engine
│   │   ├── interceptor.py        # Request interceptor
│   │   └── discovery.py          # Schema discovery
│   └── tools/
│       └── chaos_api.py          # Mock API with schema drift
├── app.py                        # Streamlit UI
├── toolbench_bridge.py           # ToolBench integration
├── run.py                        # Basic test script
├── test_sbsa.py                  # SBSA engine tests
├── requirements.txt              # Python dependencies
├── START.sh                      # Automatic startup script
└── README.md                     # This file
```

---

## 🔑 Key Features

- **Semantic Schema Alignment (SBSA)**: Uses sentence-transformers + Hungarian algorithm
- **Zero LLM Calls**: Deterministic healing without additional API costs
- **Visual Debugging**: See agent thoughts and healing process in real-time
- **Model Agnostic**: Works with any LLM (Claude, GPT, etc.)

---

## 📚 Additional Resources

- `READY_TO_RUN.md` - Quick start guide
- `RUN_GUIDE.md` - Detailed usage instructions
- `SETUP.md` - Original setup documentation
- `Project_SPEC.md` - Technical specification

---

## 🤝 Contributing

When contributing, ensure:
1. All paths use `os.path.join()` for cross-platform compatibility
2. No hardcoded absolute paths in committed code
3. Update this README if adding new configuration requirements

---

## 📝 License

[Add your license here]

---

## ⚠️ Important Notes

- The `data` folder is NOT included in the repository due to size
- You must download it separately and place it in the project root
- All absolute paths must be updated to match your system
- ToolBench must be installed separately

---

**Need Help?** Check the troubleshooting section or open an issue.
