# 🚀 AI Employee - Exact Commands to Run

## ✅ System Status: WORKING

**Last Test:** 2026-03-15 16:33
**Result:** ✅ All tasks processed successfully

---

## 📋 The Problem You Had

**Your command:**
```bash
python orchestrator.py ..\ --interval 30
```

**Issues:**
1. ❌ `..\` points to **parent folder** (not the vault)
2. ❌ Missing `--auto` flag (needed for continuous mode)

**What happened:**
```
Vault path: C:\Users\Lenovo\Documents\GitHub  ← Wrong folder!
```

---

## ✅ Correct Commands

### Option 1: Process Once (Recommended for Testing)

```bash
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE
python orchestrator.py AI_Employee_Vault --once
```

**What it does:**
- Processes all pending tasks in `Needs_Action/`
- Triggers Qwen Code to analyze
- Moves completed tasks to `Done/`
- Updates Dashboard
- Exits when done

---

### Option 2: Continuous Auto-Processing

**Terminal 1 (Watcher - Required):**
```bash
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE
python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Inbox
```
*Keep this running! Watches for new files.*

**Terminal 2 (Orchestrator - Auto Mode):**
```bash
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE
python orchestrator.py AI_Employee_Vault --auto --interval 10
```
*Keeps checking every 10 seconds for new tasks.*

---

### Option 3: Manual Drop + Process (Simplest)

**Step 1: Create task file**
```bash
echo "Send invoice to client@example.com" > AI_Employee_Vault\Inbox\task.txt
```

**Step 2: Run orchestrator once**
```bash
python orchestrator.py AI_Employee_Vault --once
```

**Step 3: Verify**
```bash
dir AI_Employee_Vault\Done
```

---

## 🧪 Complete Test (Copy & Paste)

```bash
# Navigate to project
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE

# Create a test task
echo "Test task - please process" > AI_Employee_Vault\Inbox\test1.txt

# Run orchestrator once
python orchestrator.py AI_Employee_Vault --once

# Check results
echo === NEEDS_ACTION (should be empty) ===
dir AI_Employee_Vault\Needs_Action

echo === DONE (should have the task) ===
dir AI_Employee_Vault\Done

echo === LATEST LOG ===
type AI_Employee_Vault\Logs\2026-03-15.log
```

---

## 📊 Expected Output

### When Running Orchestrator:
```
2026-03-15 16:35:00 - Orchestrator - INFO - Orchestrator initialized
2026-03-15 16:35:00 - Orchestrator - INFO - Vault path: C:\...\AI_Employee_Vault
2026-03-15 16:35:00 - Orchestrator - INFO - Found 1 pending task(s)
2026-03-15 16:35:02 - Orchestrator - INFO - Qwen Code found: 0.12.3
2026-03-15 16:35:02 - Orchestrator - INFO - Running Qwen Code: Read all files...
2026-03-15 16:35:30 - Orchestrator - INFO - Qwen Code completed successfully
2026-03-15 16:35:30 - Orchestrator - INFO - Moved FILE_... to Done/
2026-03-15 16:35:30 - Orchestrator - INFO - Dashboard updated
2026-03-15 16:35:30 - Orchestrator - INFO - Cycle complete. Processed 1 task(s)
```

### Directory Check:
```
Needs_Action\  → 0 files (empty)
Done\          → 1 file (FILE_...test1.md)
```

---

## ⚠️ Common Mistakes

| Wrong Command | Problem | Correct Command |
|---------------|---------|-----------------|
| `python orchestrator.py ..\` | Wrong path | `python orchestrator.py AI_Employee_Vault` |
| `python orchestrator.py --auto` | Missing path | `python orchestrator.py AI_Employee_Vault --auto` |
| `python orchestrator.py --interval 30` | Missing --auto | `python orchestrator.py AI_Employee_Vault --auto --interval 30` |
| `python orchestrator.py` | Missing path | `python orchestrator.py AI_Employee_Vault --once` |

---

## 🎯 Daily Workflow Commands

### Morning Setup (2 terminals):

**Terminal 1:**
```bash
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE
python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Inbox
```

**Terminal 2:**
```bash
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE
python orchestrator.py AI_Employee_Vault --auto --interval 30
```

### During the Day:

Just drop files in:
```bash
echo "Your task here" > AI_Employee_Vault\Inbox\task.txt
```

### Evening Check:

```bash
dir AI_Employee_Vault\Done
type AI_Employee_Vault\Logs\2026-03-15.log
```

---

## 🔍 Verification Commands

| Check | Command |
|-------|---------|
| **Pending tasks** | `dir AI_Employee_Vault\Needs_Action` |
| **Completed tasks** | `dir AI_Employee_Vault\Done` |
| **Today's logs** | `type AI_Employee_Vault\Logs\2026-03-15.log` |
| **Dashboard** | `type AI_Employee_Vault\Dashboard.md` |
| **Qwen installed** | `qwen --version` |
| **Watcher running** | `tasklist \| findstr python` |

---

## ✅ Success Indicators

You'll know it's working when:

1. ✅ Orchestrator finds "Vault path: ...AI_Employee_Vault" (not parent folder)
2. ✅ Log shows "Found X pending task(s)"
3. ✅ Log shows "Qwen Code found: 0.12.3"
4. ✅ Log shows "Qwen Code completed successfully"
5. ✅ Log shows "Moved FILE_... to Done/"
6. ✅ `Needs_Action\` becomes empty
7. ✅ `Done\` has the processed files

---

## 🆘 If Something Goes Wrong

**Step 1:** Check you're in the right directory
```bash
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE
```

**Step 2:** Verify vault exists
```bash
dir AI_Employee_Vault
```

**Step 3:** Check Qwen is installed
```bash
qwen --version
```

**Step 4:** Check logs for errors
```bash
type AI_Employee_Vault\Logs\2026-03-15.log
```

**Step 5:** Try the simple test
```bash
python orchestrator.py AI_Employee_Vault --once
```

---

## 📖 Documentation Files

- `README.md` - Full documentation
- `COMMANDS.md` - Quick command reference
- `TESTING_STEPS.md` - Detailed testing guide
- `BRONZE_TIER_COMPLETE.md` - Completion checklist

---

*AI Employee v0.1 (Bronze Tier) - Quick Start Commands*
*Last Updated: 2026-03-15*
