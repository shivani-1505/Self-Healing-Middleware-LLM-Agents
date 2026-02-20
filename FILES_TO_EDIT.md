# 📝 Files to Edit - Quick Reference

This is a quick reference showing exactly which files need editing and what to change.

---

## Summary: 6 Files to Edit

### ToolBench Path (4 files)
1. `app.py` - Line 9
2. `run.py` - Line 6
3. `toolbench_bridge.py` - Line 7
4. `compare_claude.py` - Line 10

### Data Folder Path (2 files)
5. `app.py` - Line ~77
6. `run.py` - Line ~16

---

## Visual Guide

```
📁 Self-Healing-Middleware-LLM-Agents/
│
├── 📄 app.py
│   ├── Line 9:  TOOLBENCH_PATH = "..."        ← EDIT THIS
│   └── Line 77: tool_root_dir = "..."         ← EDIT THIS
│
├── 📄 run.py
│   ├── Line 6:  TOOLBENCH_PATH = "..."        ← EDIT THIS
│   └── Line 16: tool_root_dir = "..."         ← EDIT THIS
│
├── 📄 toolbench_bridge.py
│   └── Line 7:  TOOLBENCH_PATH = "..."        ← EDIT THIS
│
└── 📄 compare_claude.py
    └── Line 10: TOOLBENCH_PATH = "..."        ← EDIT THIS
```

---

## What to Change

### Change 1: ToolBench Path (4 locations)

**Find this:**
```python
TOOLBENCH_PATH = "/Users/bshivn/ToolBench"
```

**Replace with:**
```python
TOOLBENCH_PATH = "/your/actual/path/to/ToolBench"
```

**Locations:**
- `app.py:9`
- `run.py:6`
- `toolbench_bridge.py:7`
- `compare_claude.py:10`

---

### Change 2: Data Folder Path (2 locations)

**Find this:**
```python
tool_root_dir = "/Users/bshivn/Downloads/data/toolenv/tools/"
```

**Replace with (if data in project root):**
```python
tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")
```

**OR (if data elsewhere):**
```python
tool_root_dir = "/your/path/to/data/toolenv/tools/"
```

**Locations:**
- `app.py:77` (inside `class MockArgs`)
- `run.py:16` (inside `class MockArgs`)

---

## Checklist

- [ ] `app.py` line 9 - ToolBench path updated
- [ ] `run.py` line 6 - ToolBench path updated
- [ ] `toolbench_bridge.py` line 7 - ToolBench path updated
- [ ] `compare_claude.py` line 10 - ToolBench path updated
- [ ] `app.py` line 77 - Data path updated
- [ ] `run.py` line 16 - Data path updated

---

## Quick Commands

### Find Your ToolBench Path
```bash
find ~ -name "ToolBench" -type d 2>/dev/null
```

### Verify Data Folder
```bash
ls data/toolenv/tools/Weather/weather_api_167.json
```

### Test Configuration
```bash
python -c "from toolbench_bridge import HealedToolEnv; print('✅ All good!')"
```

---

## Need More Details?

See **`PATH_CONFIGURATION_GUIDE.md`** for:
- Exact code context around each line
- Step-by-step instructions
- Common mistakes to avoid
- Verification commands
- Troubleshooting tips

---

## Quick Edit Commands

### Using sed (Linux/macOS)
```bash
# Replace ToolBench path in all 4 files
sed -i '' 's|/Users/bshivn/ToolBench|/your/path/to/ToolBench|g' app.py
sed -i '' 's|/Users/bshivn/ToolBench|/your/path/to/ToolBench|g' run.py
sed -i '' 's|/Users/bshivn/ToolBench|/your/path/to/ToolBench|g' toolbench_bridge.py
sed -i '' 's|/Users/bshivn/ToolBench|/your/path/to/ToolBench|g' compare_claude.py

# Replace data path (if data in project root)
sed -i '' 's|/Users/bshivn/Downloads/data/toolenv/tools/|" + os.path.join(os.getcwd(), "data/toolenv/tools/")|g' app.py
sed -i '' 's|/Users/bshivn/Downloads/data/toolenv/tools/|" + os.path.join(os.getcwd(), "data/toolenv/tools/")|g' run.py
```

### Using VS Code
1. Open VS Code in project folder
2. Press `Cmd+Shift+F` (Mac) or `Ctrl+Shift+F` (Windows)
3. Search for: `/Users/bshivn/ToolBench`
4. Replace with: `/your/path/to/ToolBench`
5. Click "Replace All"
6. Repeat for data path

---

## Done!

Once all 6 edits are complete, run:
```bash
./START.sh
```

🎉 Your system should now start successfully!
