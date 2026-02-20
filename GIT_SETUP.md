# Git Configuration and Push Guide

## Step 1: Configure Git User

Set your git username and email (replace with your actual details):

```bash
# Set your name
git config user.name "Your Name"

# Set your email
git config user.email "your.email@example.com"

# Verify the configuration
git config user.name
git config user.email
```

**Example:**
```bash
git config user.name "John Smith"
git config user.email "john.smith@gmail.com"
```

---

## Step 2: Check Current Status

```bash
git status
```

This shows all the files that have been modified or added.

---

## Step 3: Add Files to Commit

### Option A: Add All Files
```bash
git add .
```

### Option B: Add Specific Files
```bash
# Add documentation files
git add *.md

# Add configuration files
git add requirements.txt START.sh install.sh

# Add modified Python files
git add app.py run.py toolbench_bridge.py compare_claude.py
```

---

## Step 4: Commit Changes

```bash
git commit -m "Add comprehensive documentation and setup guides

- Added detailed path configuration guides
- Created setup checklists and quick start guides
- Updated all file paths for new users
- Added automatic startup script
- Included complete requirements.txt
- Fixed ToolBench integration paths"
```

---

## Step 5: Push to GitHub

### If this is your first push:
```bash
# Check remote
git remote -v

# If no remote exists, add it:
git remote add origin https://github.com/yourusername/your-repo-name.git

# Push
git push -u origin main
```

### If remote already exists:
```bash
git push
```

---

## Authentication Options

### Option 1: Personal Access Token (Recommended)

1. Go to GitHub.com → Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Select scopes: `repo` (full control)
4. Copy the token
5. When prompted for password, use the token instead

### Option 2: SSH Key

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your.email@example.com"

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH and GPG keys → New SSH key
```

Then use SSH URL:
```bash
git remote set-url origin git@github.com:yourusername/your-repo-name.git
```

---

## Complete Command Sequence

```bash
# 1. Configure git
git config user.name "Your Name"
git config user.email "your.email@example.com"

# 2. Check status
git status

# 3. Add all files
git add .

# 4. Commit
git commit -m "Add comprehensive documentation and setup guides"

# 5. Push
git push
```

---

## Troubleshooting

### "Permission denied"
→ You need to authenticate. Use a Personal Access Token or SSH key.

### "Remote origin already exists"
```bash
# Check current remote
git remote -v

# Update remote URL if needed
git remote set-url origin https://github.com/yourusername/your-repo-name.git
```

### "Your branch is behind"
```bash
# Pull first, then push
git pull origin main
git push
```

### "Merge conflict"
```bash
# Pull and resolve conflicts
git pull origin main
# Fix conflicts in files
git add .
git commit -m "Resolve merge conflicts"
git push
```

---

## What Will Be Committed

Based on `git status`, these files will be committed:

**Modified files:**
- app.py
- run.py
- toolbench_bridge.py
- compare_claude.py

**New files:**
- README.md
- START_HERE.md
- FILES_TO_EDIT.md
- PATH_CONFIGURATION_GUIDE.md
- QUICK_START.md
- SETUP_CHECKLIST.md
- DOCUMENTATION_INDEX.md
- FIXES_APPLIED.md
- READY_TO_RUN.md
- RUN_GUIDE.md
- SETUP.md
- START.sh
- install.sh
- requirements.txt

**Excluded (in .gitignore):**
- data/ folder
- .venv/
- __pycache__/
- .DS_Store

---

## Quick Reference

```bash
# Configure
git config user.email "your.email@example.com"

# Add, commit, push
git add .
git commit -m "Your message"
git push
```
