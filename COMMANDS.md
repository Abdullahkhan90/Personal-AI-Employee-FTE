# AI Employee - Complete Command Reference

## Quick Start (Run These Commands Daily)

### Morning: Start the System

```bash
# 1. Navigate to project directory
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE

# 2. Start the File Watcher (runs continuously)
python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Inbox
```

**Keep this terminal open!** The watcher monitors for new files 24/7.

---

### Evening: Process Tasks

**Option A: Using Orchestrator (Recommended)**

```bash
# Open NEW terminal and run:
cd C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE
python orchestrator.py AI_Employee_Vault --once
```

**Option B: Manual Qwen Code**

```bash
cd AI_Employee_Vault
qwen "Read all files in Needs_Action and process pending tasks"
```

---

## Complete Command Reference

### File Watcher Commands

| Command | Description |
|---------|-------------|
| `python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Inbox` | Start file watcher |
| `Ctrl+C` | Stop watcher |
| `tasklist \| findstr python` | Check if watcher is running |

---

### Orchestrator Commands

| Command | Description |
|---------|-------------|
| `python orchestrator.py AI_Employee_Vault --once` | Process tasks once and exit |
| `python orchestrator.py AI_Employee_Vault --auto` | Auto-process tasks continuously |
| `python orchestrator.py AI_Employee_Vault --auto --interval 30` | Auto-process every 30 seconds |
| `python orchestrator.py AI_Employee_Vault --help` | Show all options |

---

### Qwen Code Commands

| Command | Description |
|---------|-------------|
| `qwen --version` | Check Qwen Code version |
| `qwen "your prompt"` | Run Qwen with prompt |
| `cd AI_Employee_Vault && qwen "Read Needs_Action folder"` | Process tasks from vault |

---

### File Operations

| Command | Description |
|---------|-------------|
| `dir AI_Employee_Vault\Inbox` | List files in Inbox |
| `dir AI_Employee_Vault\Needs_Action` | List pending tasks |
| `dir AI_Employee_Vault\Done` | List completed tasks |
| `type AI_Employee_Vault\Logs\2026-03-15.log` | View today's logs |

---

### Task Management

| Command | Description |
|---------|-------------|
| `echo "task description" > AI_Employee_Vault\Inbox\task.txt` | Add new task |
| `move AI_Employee_Vault\Needs_Action\*.md AI_Employee_Vault\Done\` | Move tasks to Done |
| `copy AI_Employee_Vault\Inbox\* AI_Employee_Vault\Needs_Action\` | Manual file copy |

---

## Workflows

### Workflow 1: Add and Process a Task

```bash
# Step 1: Create task file
echo "Send invoice to Acme Corp for $500" > AI_Employee_Vault\Inbox\task.txt

# Step 2: Watcher auto-creates action file (automatic)

# Step 3: Process with orchestrator
python orchestrator.py AI_Employee_Vault --once

# Step 4: Check results
dir AI_Employee_Vault\Done
type AI_Employee_Vault\Logs\2026-03-15.log
```

---

### Workflow 2: Run in Auto Mode (Full Automation)

```bash
# Terminal 1: Start watcher (keep running)
python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Inbox

# Terminal 2: Start orchestrator in auto mode
python orchestrator.py AI_Employee_Vault --auto --interval 60
```

Now the system is fully automated:
- Watcher detects new files → Creates action files
- Orchestrator checks every 60 seconds → Processes with Qwen Code

---

### Workflow 3: Manual Processing

```bash
# 1. Drop file in Inbox
echo "Review this document" > AI_Employee_Vault\Inbox\review.txt

# 2. Navigate to vault
cd AI_Employee_Vault

# 3. Run Qwen Code manually
qwen "Read Needs_Action folder and process all pending tasks"

# 4. Review output and move completed tasks
move Needs_Action\*.md Done\
```

---

## Troubleshooting Commands

### Problem: Watcher Not Running

```bash
# Check if Python is running
tasklist | findstr python

# Restart watcher
python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Inbox
```

---

### Problem: Qwen Code Not Found

```bash
# Check installation
qwen --version

# Install if needed
npm install -g @anthropic/claude-code

# Verify PATH
where qwen
```

---

### Problem: Orchestrator Fails

```bash
# Check Qwen is accessible
qwen --version

# Run with verbose output
python orchestrator.py AI_Employee_Vault --once -v

# Check logs
type AI_Employee_Vault\Logs\*.log
```

---

### Problem: Permission Denied

```bash
# Close any open files in vault
# Stop watcher (Ctrl+C)
# Restart as administrator if needed
```

---

## System Architecture Quick Reference

```
┌─────────────────────────────────────────────────────────────┐
│                    DAILY WORKFLOW                           │
└─────────────────────────────────────────────────────────────┘

1. YOU: Drop file in Inbox/
        ↓
2. WATCHER: Detects → Creates action file in Needs_Action/
        ↓
3. ORCHESTRATOR: Triggers Qwen Code
        ↓
4. QWEN CODE: Reads → Plans → Processes → Moves to Done/
        ↓
5. DASHBOARD: Updated automatically
```

---

## Environment Variables (Optional)

Create `.env` file in project root for advanced configuration:

```bash
# .env
VAULT_PATH=C:\Users\Lenovo\Documents\GitHub\Personal-AI-Employee-FTE\AI_Employee_Vault
LOG_LEVEL=INFO
AUTO_APPROVE_THRESHOLD=100
DRY_RUN=false
```

---

## Quick Reference Card

```
┌────────────────────────────────────────────────────────────┐
│  MORNING: python watchers/filesystem_watcher.py ...       │
│  EVENING: python orchestrator.py AI_Employee_Vault --once │
│  CHECK:   dir AI_Employee_Vault\Needs_Action              │
│  LOGS:    type AI_Employee_Vault\Logs\*.log               │
└────────────────────────────────────────────────────────────┘
```

---

## File Locations

| File | Path |
|------|------|
| Watcher Script | `watchers/filesystem_watcher.py` |
| Orchestrator | `orchestrator.py` |
| Dashboard | `AI_Employee_Vault/Dashboard.md` |
| Company Rules | `AI_Employee_Vault/Company_Handbook.md` |
| Business Goals | `AI_Employee_Vault/Business_Goals.md` |
| Logs | `AI_Employee_Vault/Logs/` |

---

*AI Employee v0.1 (Bronze Tier) - Powered by Qwen Code*
