# Setup Checklist for New Users

Follow these steps in order. Check off each step as you complete it.

---

## Step 1: Clone Repository
```bash
git clone <repo-url>
cd Self-Healing-Middleware-LLM-Agents
```
- [ ] Repository cloned
- [ ] Changed into project directory

---

## Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```
- [ ] All packages installed without errors

---

## Step 3: Download Data Folder

The `data` folder is NOT in the repository. You need to download it separately.

**Download link:** [Add your link here]

**After downloading:**
```bash
# Extract and move to project root
# Final structure should be:
# Self-Healing-Middleware-LLM-Agents/
# ├── data/
# │   └── toolenv/
# │       └── tools/
# │           └── Weather/
# │               └── weather_api_167.json
# ├── app.py
# └── ...
```

**Verify:**
```bash
ls -la data/toolenv/tools/Weather/weather_api_167.json
```

- [ ] Data folder downloaded
- [ ] Data folder placed in project root
- [ ] weather_api_167.json file exists

---

## Step 4: Update ToolBench Path

You need to update the path to your ToolBench installation in 4 files.

**Find your ToolBench path:**
```bash
# Example paths:
# macOS/Linux: /Users/yourname/ToolBench
# Windows: C:/Users/yourname/ToolBench
```

**Files to update:**

### File 1: `app.py`
- [ ] Open `app.py`
- [ ] Go to line 9
- [ ] Change `TOOLBENCH_PATH = "/Users/bshivn/ToolBench"` to your path
- [ ] Save file

### File 2: `run.py`
- [ ] Open `run.py`
- [ ] Go to line 6
- [ ] Change `TOOLBENCH_PATH = "/Users/bshivn/ToolBench"` to your path
- [ ] Save file

### File 3: `toolbench_bridge.py`
- [ ] Open `toolbench_bridge.py`
- [ ] Go to line 7
- [ ] Change `TOOLBENCH_PATH = "/Users/bshivn/ToolBench"` to your path
- [ ] Save file

### File 4: `compare_claude.py`
- [ ] Open `compare_claude.py`
- [ ] Go to line 10
- [ ] Change `TOOLBENCH_PATH = "/Users/bshivn/ToolBench"` to your path
- [ ] Save file

---

## Step 5: Update Data Folder Path

**If data folder is in project root (recommended):**

### File 1: `app.py`
- [ ] Open `app.py`
- [ ] Find `class MockArgs:` (around line 77)
- [ ] Change `tool_root_dir = "/Users/bshivn/Downloads/data/toolenv/tools/"`
- [ ] To: `tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")`
- [ ] Save file

### File 2: `run.py`
- [ ] Open `run.py`
- [ ] Find `class MockArgs:` (around line 16)
- [ ] Change `tool_root_dir = "/Users/bshivn/Downloads/data/toolenv/tools/"`
- [ ] To: `tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")`
- [ ] Save file

**If data folder is elsewhere:**
- [ ] Update both files with your absolute path to `data/toolenv/tools/`

**📖 Need more details?** See `PATH_CONFIGURATION_GUIDE.md` for exact code context and examples.

---

## Step 6: Make START.sh Executable
```bash
chmod +x START.sh
```
- [ ] START.sh is executable

---

## Step 7: Test the Setup

Run these verification commands:

```bash
# Test 1: Check imports
python -c "from toolbench_bridge import HealedToolEnv; print('✅ OK')"
```
- [ ] No import errors

```bash
# Test 2: Check SBSA engine
python -c "from self_healing_agent.core.sbsa_engine import SBSAEngine; print('✅ OK')"
```
- [ ] SBSA engine loads successfully

---

## Step 8: Run the System

```bash
./START.sh
```

**Expected output:**
```
🚀 Starting Self-Healing Agent System
======================================

✅ Data directory found

🌪️  Starting Chaos API on port 8000...
✅ Chaos API started (PID: XXXX)

🎨 Starting Streamlit UI...
   The UI will open in your browser automatically
```

- [ ] Chaos API started
- [ ] Streamlit UI opened in browser
- [ ] No errors in terminal

---

## Step 9: Test in Browser

In the Streamlit UI:

1. Type: "What's the weather in London?"
2. Press Enter

**Expected result:**
- [ ] See agent thought bubble
- [ ] See SBSA healing trace
- [ ] See weather card with temperature

---

## ✅ Setup Complete!

If all checkboxes are checked, your system is ready to use.

---

## 🐛 Common Issues

### "No module named 'toolbench'"
→ Check Step 4: ToolBench path not updated correctly

### "FileNotFoundError: weather_api_167.json"
→ Check Step 3 & 5: Data folder not in correct location

### "Port 8000 already in use"
→ Run: `lsof -ti:8000 | xargs kill -9`

### "Permission denied: START.sh"
→ Run: `chmod +x START.sh`

---

## 📝 Quick Reference

**Start system:**
```bash
./START.sh
```

**Stop system:**
- Press `Ctrl+C` in terminal

**Test SBSA:**
```bash
python test_sbsa.py
```

**Debug similarity:**
```bash
python debug_similarity.py
```

---

**Need more help?** See `README.md` for detailed documentation.
