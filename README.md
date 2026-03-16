# AI Employee - Bronze Tier

> **Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.**

This is a **Bronze Tier** implementation of the Personal AI Employee system - a digital FTE (Full-Time Equivalent) that proactively manages personal and business affairs using **Qwen Code** as the reasoning engine and **Obsidian** as the knowledge dashboard.

## What is Bronze Tier?

Bronze Tier is the **Minimum Viable Deliverable** with:
- ✅ Obsidian vault with Dashboard.md and Company_Handbook.md
- ✅ One working Watcher script (File System monitoring)
- ✅ Claude Code integration for reading/writing to vault
- ✅ Basic folder structure: /Inbox, /Needs_Action, /Done

**Estimated Setup Time:** 8-12 hours

---

## Quick Start

### 1. Prerequisites

| Software | Version | Purpose |
|----------|---------|---------|
| [Python](https://www.python.org/downloads/) | 3.13+ | Watcher scripts |
| [Obsidian](https://obsidian.md/download) | v1.10.6+ | Knowledge base |
| [Qwen Code](https://github.com/anthropics/qwen-code) | Latest | Reasoning engine |
| [Node.js](https://nodejs.org/) | v24+ LTS | MCP servers (future) |

### 2. Installation

```bash
# Clone or navigate to the project directory
cd Personal-AI-Employee-FTE

# Install Python dependencies
pip install -r watchers/requirements.txt
```

### 3. Setup Obsidian Vault

The vault is already created at `AI_Employee_Vault/` with this structure:

```
AI_Employee_Vault/
├── Dashboard.md          # Main control panel
├── Company_Handbook.md   # Rules of Engagement
├── Business_Goals.md     # Q1 2026 Objectives
├── Inbox/                # Drop folder for files
├── Needs_Action/         # Pending tasks (auto-created by watchers)
├── Done/                 # Completed tasks
├── Plans/                # Claude-generated plans
├── Pending_Approval/     # Awaiting human review
├── Approved/             # Approved actions
├── Rejected/             # Rejected actions
├── Logs/                 # Activity logs
├── Briefings/            # Weekly CEO reports
├── Invoices/             # Generated invoices
├── Accounting/           # Financial records
└── Updates/              # Sync updates (future)
```

### 4. Start the File Watcher

```bash
# Start the filesystem watcher
python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Inbox
```

The watcher will:
1. Monitor the `Inbox` folder for new files
2. Copy files to `Needs_Action/` with timestamps
3. Create metadata `.md` files for Claude to process

### 5. Start the Orchestrator (Optional - Auto Process)

```bash
# Start orchestrator in auto mode (continuously monitors and processes)
python orchestrator.py AI_Employee_Vault --auto

# Or run once to process pending tasks
python orchestrator.py AI_Employee_Vault --once
```

The orchestrator will:
1. Check `Needs_Action/` for pending tasks
2. Automatically trigger Qwen Code to process them
3. Update Dashboard.md with progress
4. Log all activity

### 6. Open Vault in Obsidian

```bash
# Open Obsidian and select the AI_Employee_Vault folder
# Or use command line (if obsidian:// protocol is registered)
obsidian://open?vault=AI_Employee_Vault
```

---

## How It Works

### Architecture: Perception → Reasoning → Action

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   File Watcher  │────▶│   Qwen Code      │────▶│  MCP Servers    │
│   (Perception)  │     │   (Reasoning)    │     │   (Action)      │
└─────────────────┘     └──────────────────┘     └─────────────────┘
        │                       │                        │
        ▼                       ▼                        ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Obsidian Vault                             │
│  /Inbox → /Needs_Action → /Plans → /Approved → /Done           │
└─────────────────────────────────────────────────────────────────┘
```

### File Drop Workflow

1. **Drop a file** into `AI_Employee_Vault/Inbox/`
2. **Watcher detects** the new file and creates:
   - Copy in `Needs_Action/` with timestamp
   - Metadata `.md` file with task details
3. **Qwen Code processes** the task:
   - Reads files from `Needs_Action/`
   - Creates plan in `Plans/`
   - Requests approval if needed
   - Moves completed items to `Done/`

### Example: Processing a Dropped File

```bash
# 1. Drop a file
echo "Send invoice to client@example.com" > AI_Employee_Vault/Inbox/task.txt

# 2. Watcher creates action file
# AI_Employee_Vault/Needs_Action/FILE_20260315_task.md

# 3. Qwen Code processes (run manually or via orchestrator)
python orchestrator.py AI_Employee_Vault --once
```

---

## Using Qwen Code

### Basic Commands

```bash
# Navigate to vault directory
cd AI_Employee_Vault

# Process pending tasks
qwen "Read all files in /Needs_Action folder and create action plans"

# Generate weekly briefing
qwen "Review /Done folder and /Business_Goals.md, create weekly briefing"

# Update dashboard
qwen "Update Dashboard.md with current pending tasks and recent activity"
```

### Orchestrator Mode (Recommended)

For autonomous multi-step tasks, use the orchestrator:

```bash
# Start orchestrator in auto mode (keeps monitoring and processing)
python orchestrator.py AI_Employee_Vault --auto

# Or run once to process all pending tasks
python orchestrator.py AI_Employee_Vault --once
```

---

## Configuration

### Company Handbook

Edit `Company_Handbook.md` to customize:
- Communication rules (email, WhatsApp, social media)
- Financial approval thresholds
- Task prioritization
- Working hours
- Escalation paths

### Business Goals

Edit `Business_Goals.md` to set:
- Revenue targets
- Key metrics
- Active projects
- Subscription tracking

---

## Testing

### Verify Orchestrator is Working

```bash
# 1. Drop a test file
echo "Test content" > AI_Employee_Vault/Inbox/test.txt

# 2. Run orchestrator once
python orchestrator.py AI_Employee_Vault --once

# 3. Check Needs_Action folder
dir AI_Employee_Vault\Needs_Action

# Expected: Qwen Code processed the task
```

### Check Logs

```bash
# View today's log (Windows)
type AI_Employee_Vault\Logs\2026-03-15.log

# View today's log (Linux/Mac)
cat AI_Employee_Vault/Logs/2026-03-15.log
```

---

## Upgrading to Silver Tier

To add more capabilities:

| Feature | Description | Effort |
|---------|-------------|--------|
| Gmail Watcher | Monitor Gmail for important emails | +4 hours |
| WhatsApp Watcher | Monitor WhatsApp for keywords | +4 hours |
| MCP Email Server | Send emails autonomously | +4 hours |
| HITL Workflow | Human-in-the-loop approvals | +2 hours |
| Scheduled Tasks | Cron/Task Scheduler integration | +2 hours |

---

## Troubleshooting

### Watcher Not Creating Files

1. Check if watcher is running: `tasklist | findstr python`
2. Check logs: `type AI_Employee_Vault\Logs\*.log`
3. Verify folder permissions
4. Restart watcher

### Qwen Code Not Found

```bash
# Install Qwen Code
npm install -g @anthropic/claude-code

# Verify installation
qwen --version
```

### Orchestrator Not Processing

1. Check Qwen Code is installed: `qwen --version`
2. Check orchestrator logs: `type AI_Employee_Vault\Logs\*.log`
3. Run with verbose output: `python orchestrator.py AI_Employee_Vault --once -v`

### Obsidian Not Syncing

1. Ensure vault path is correct
2. Check file permissions
3. Close and reopen Obsidian
4. Verify `.md` files are valid Markdown

---

## Security Notes

- ⚠️ **Never commit** `.env` files with credentials
- ⚠️ **Never share** your Obsidian vault publicly
- ✅ Use environment variables for API keys
- ✅ Review logs regularly
- ✅ Start with Dry Run mode for testing

---

## Resources

- **Full Blueprint**: `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Research Meetings**: Wednesdays 10:00 PM PKT
  - Zoom: 871 8870 7642 (Passcode: 744832)
  - YouTube: https://www.youtube.com/@panaversity

---

## License

This project is part of the Personal AI Employee Hackathon 2026.

---

*Built with ❤️ by AI Employee v0.1 (Bronze Tier) - Powered by Qwen Code*
