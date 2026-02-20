# 👋 START HERE - New User Guide

Welcome! This is your starting point for setting up the Self-Healing Middleware system.

---

## 🎯 Choose Your Path

### Path 1: I Want the Quickest Setup
→ Read **`QUICK_START.md`** (5 steps, ~10 minutes)

### Path 2: I Want Step-by-Step Instructions
→ Read **`SETUP_CHECKLIST.md`** (interactive checklist)

### Path 3: I'm Confused About Which Files to Edit
→ Read **`FILES_TO_EDIT.md`** (visual guide) or **`PATH_CONFIGURATION_GUIDE.md`** (detailed)

### Path 4: I Want Complete Documentation
→ Read **`README.md`** (comprehensive guide)

---

## 📋 What You Need

Before starting, make sure you have:

1. **Python 3.8+** installed
2. **ToolBench** repository cloned somewhere on your machine
3. **Data folder** downloaded (not in this repo)
4. **10-15 minutes** for setup

---

## 🚀 Super Quick Overview

If you just want to know what to do:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download data folder → place in project root as ./data/

# 3. Edit 6 files (see FILES_TO_EDIT.md for details):
#    - Update ToolBench path in 4 files
#    - Update data path in 2 files

# 4. Run
./START.sh
```

---

## 📚 All Documentation Files

| File | What It's For |
|------|---------------|
| **FILES_TO_EDIT.md** | Quick visual guide showing which files to edit |
| **PATH_CONFIGURATION_GUIDE.md** | Detailed guide with exact line numbers and code context |
| **QUICK_START.md** | 5-step quick setup |
| **SETUP_CHECKLIST.md** | Interactive checklist |
| **README.md** | Complete documentation |
| **DOCUMENTATION_INDEX.md** | Guide to all docs |
| **FIXES_APPLIED.md** | Technical details of all fixes |
| **READY_TO_RUN.md** | Usage guide (after setup) |

---

## ⚡ The 6 Files You Need to Edit

### ToolBench Path (4 files):
1. `app.py` - Line 9
2. `run.py` - Line 6
3. `toolbench_bridge.py` - Line 7
4. `compare_claude.py` - Line 10

Change: `TOOLBENCH_PATH = "/Users/bshivn/ToolBench"`
To: `TOOLBENCH_PATH = "/your/path/to/ToolBench"`

### Data Path (2 files):
5. `app.py` - Line ~77
6. `run.py` - Line ~16

Change: `tool_root_dir = "/Users/bshivn/Downloads/data/toolenv/tools/"`
To: `tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")`

**See `FILES_TO_EDIT.md` or `PATH_CONFIGURATION_GUIDE.md` for detailed instructions!**

---

## 🎓 What This System Does

This is a self-healing middleware for LLM agents that:
- Automatically fixes API schema drift
- Uses semantic matching (no LLM calls needed)
- Works with any LLM (Claude, GPT, etc.)
- Demonstrates the SBSA (Semantic Bipartite Schema Alignment) algorithm

---

## 🆘 Need Help?

### "I don't know where my ToolBench is"
```bash
find ~ -name "ToolBench" -type d 2>/dev/null
```

### "I don't have the data folder"
The data folder is NOT in this repo. You need to download it separately.
[Add download link here]

### "I'm getting import errors"
```bash
pip install -r requirements.txt
```

### "I'm confused about paths"
Read `PATH_CONFIGURATION_GUIDE.md` - it has exact line numbers and code context.

### "Something isn't working"
Check the troubleshooting section in `README.md`

---

## ✅ Quick Verification

After setup, test with:
```bash
python -c "from toolbench_bridge import HealedToolEnv; print('✅ Setup successful!')"
```

If this works, you're ready to run:
```bash
./START.sh
```

---

## 🎉 Next Steps

Once the system is running:
1. Browser will open to `http://localhost:8501`
2. Try: "What's the weather in London?"
3. Watch the SBSA healing process in action!

See `READY_TO_RUN.md` for what to try next.

---

**Ready to start?** Pick your path above and let's go! 🚀
