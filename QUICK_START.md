# 🚀 Quick Start Guide

Get up and running in 5 steps!

---

## Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```
⏱️ Takes ~5 minutes

---

## Step 2: Get Data Folder
Download the `data` folder and place it in the project root:
```
Self-Healing-Middleware-LLM-Agents/
├── data/              ← Place here
│   └── toolenv/
│       └── tools/
└── app.py
```

---

## Step 3: Update Paths

### A. ToolBench Path (4 files)
Find and replace in these files:
- `app.py` (line 9)
- `run.py` (line 6)
- `toolbench_bridge.py` (line 7)
- `compare_claude.py` (line 10)

```python
# Change this:
TOOLBENCH_PATH = "/Users/bshivn/ToolBench"

# To your path:
TOOLBENCH_PATH = "/your/path/to/ToolBench"
```

**📖 See `PATH_CONFIGURATION_GUIDE.md` for detailed instructions with exact code context!**

### B. Data Path (2 files)
If data is in project root, update these files:
- `app.py` (line ~77)
- `run.py` (line ~16)

```python
# Change this:
tool_root_dir = "/Users/bshivn/Downloads/data/toolenv/tools/"

# To this:
tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")
```

---

## Step 4: Run
```bash
./START.sh
```

---

## Step 5: Test
In the browser UI that opens:
1. Type: "What's the weather in London?"
2. Watch the magic happen! ✨

---

## 🎯 That's It!

**Need more details?** Check:
- `SETUP_CHECKLIST.md` - Step-by-step checklist
- `README.md` - Full documentation
- `FIXES_APPLIED.md` - All technical fixes

**Having issues?** See troubleshooting in `README.md`

---

## 📝 Quick Commands

```bash
# Start system
./START.sh

# Stop system
Ctrl+C

# Test SBSA
python test_sbsa.py

# Debug
python debug_similarity.py
```

---

**Happy Healing! 🛡️**
