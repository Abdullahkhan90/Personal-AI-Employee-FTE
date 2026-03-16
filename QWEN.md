# Personal AI Employee (Digital FTE)

A comprehensive architectural blueprint for building an autonomous AI agent that manages personal and business affairs 24/7 using **Claude Code** as the reasoning engine and **Obsidian** as the knowledge dashboard.

## Project Overview

This project implements a "Digital Full-Time Equivalent (FTE)" — an AI agent that proactively handles:
- **Personal Affairs**: Gmail, WhatsApp, banking transactions
- **Business Operations**: Social media posting, payment processing, task management

### Architecture

| Layer | Component | Purpose |
|-------|-----------|---------|
| **Brain** | Claude Code | Reasoning engine with Ralph Wiggum persistence loop |
| **Memory/GUI** | Obsidian (Markdown) | Local-first dashboard and long-term memory |
| **Senses** | Python Watcher Scripts | Monitor Gmail, WhatsApp, filesystems |
| **Hands** | MCP Servers | External actions (email, browser automation, payments) |

### Key Innovation: Monday Morning CEO Briefing
The AI autonomously audits bank transactions and tasks weekly, reporting revenue, bottlenecks, and proactive suggestions (e.g., "Cancel unused $200/month software subscription").

## Tech Stack

| Component | Technology |
|-----------|------------|
| Reasoning Engine | Claude Code (Pro or free tier) |
| Knowledge Base | Obsidian v1.10.6+ |
| Automation | Python 3.13+, Node.js v24+ |
| Browser Automation | Playwright MCP |
| Version Control | GitHub Desktop |
| Database (Gold Tier) | Odoo Community (self-hosted) |

## Project Structure

```
Personal-AI-Employee-FTE/
├── .qwen/skills/               # Qwen agent skills
│   └── browsing-with-playwright/
│       ├── SKILL.md            # Playwright MCP usage guide
│       ├── scripts/            # Server management scripts
│       └── references/         # Tool documentation
├── skills-lock.json            # Skill version lock file
├── Personal AI Employee Hackathon 0_*.md  # Full architectural blueprint (1201 lines)
└── QWEN.md                     # This file
```

## Building & Running

### Prerequisites Setup

```bash
# 1. Install required software
# - Claude Code: https://claude.com/product/claude-code
# - Obsidian: https://obsidian.md/download
# - Python 3.13+: https://www.python.org/downloads/
# - Node.js v24+: https://nodejs.org/
# - GitHub Desktop: https://desktop.github.com/

# 2. Verify installations
claude --version
python --version
node --version

# 3. Create Obsidian vault named "AI_Employee_Vault"
# 4. Set up UV Python project
```

### Playwright MCP Server (Browser Automation)

```bash
# Start the server (required for web automation)
bash .qwen/skills/browsing-with-playwright/scripts/start-server.sh

# Verify server is running
python3 .qwen/skills/browsing-with-playwright/scripts/verify.py

# Stop the server (when browser work is complete)
bash .qwen/skills/browsing-with-playwright/scripts/stop-server.sh
```

### Watcher Scripts (Perception Layer)

Python scripts monitor external systems and create `.md` files in `/Needs_Action` folder:

```python
# Example: Gmail Watcher pattern
# gmail_watcher.py monitors unread/important emails
# Creates: /Needs_Action/EMAIL_{message_id}.md

# Example: Filesystem Watcher
# filesystem_watcher.py uses watchdog to monitor drop folders
# Creates: /Needs_Action/FILE_{filename}.md
```

### Ralph Wiggum Loop (Persistence Pattern)

Keep Claude working autonomously until task completion:

```bash
# Start a Ralph loop
/ralph-loop "Process all files in /Needs_Action, move to /Done when complete" \
  --completion-promise "TASK_COMPLETE" \
  --max-iterations 10
```

## Development Tiers

| Tier | Scope | Time | Deliverables |
|------|-------|------|--------------|
| **Bronze** | Foundation | 8-12 hrs | Obsidian dashboard, 1 watcher, basic folder structure |
| **Silver** | Functional | 20-30 hrs | Multiple watchers, MCP server, HITL approval workflow |
| **Gold** | Autonomous | 40+ hrs | Full integration, Odoo accounting, weekly CEO briefings |
| **Platinum** | Production | 60+ hrs | Cloud deployment, Cloud/Local split, 24/7 operation |

## Key Patterns

### Human-in-the-Loop (HITL)
For sensitive actions, Claude creates approval request files:
```markdown
---
type: approval_request
action: payment
amount: 500.00
status: pending
---
Move to /Approved to execute, /Rejected to cancel.
```

### Watcher Architecture
All watchers follow the `BaseWatcher` pattern:
- Check interval: 30-120 seconds
- Output: `.md` files in `/Needs_Action`
- Logging: Structured error handling

### Folder Structure (Obsidian Vault)
```
Vault/
├── Inbox/              # Raw incoming data
├── Needs_Action/       # Pending tasks (Watcher output)
├── In_Progress/{agent}/ # Claimed tasks (prevents double-work)
├── Pending_Approval/   # HITL requests
├── Approved/           # Approved actions (triggers execution)
├── Done/               # Completed tasks
├── Plans/              # Claude-generated plans
├── Business_Goals.md   # Q1 2026 objectives
└── Briefings/          # Weekly CEO reports
```

## MCP Servers

| Server | Capabilities | Configuration |
|--------|-------------|---------------|
| `filesystem` | Read/write/list files | Built-in |
| `email-mcp` | Send/draft/search emails | Custom Node.js |
| `browser-mcp` | Navigate, click, forms | `npx @anthropic/browser-mcp` |
| `calendar-mcp` | Create/update events | Custom |
| `odoo-mcp` | Accounting actions | JSON-RPC to Odoo |

Configure in `~/.config/claude-code/mcp.json`:
```json
{
  "servers": [
    {
      "name": "browser",
      "command": "npx",
      "args": ["@anthropic/browser-mcp"],
      "env": {"HEADLESS": "true"}
    }
  ]
}
```

## Testing & Verification

```bash
# Verify Playwright MCP server
python3 scripts/verify.py
# Expected: ✓ Playwright MCP server running

# Diagnostic: Check server process
pgrep -f "@playwright/mcp"
```

## Resources

- **Full Blueprint**: `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md` (1201 lines)
- **Playwright Tools**: `.qwen/skills/browsing-with-playwright/references/playwright-tools.md`
- **Weekly Research Meeting**: Wednesdays 10:00 PM PKT on Zoom
  - Meeting ID: 871 8870 7642
  - Passcode: 744832
  - YouTube: https://www.youtube.com/@panaversity

## Cost Comparison: Human vs Digital FTE

| Metric | Human FTE | Digital FTE |
|--------|-----------|-------------|
| Availability | 40 hrs/week | 168 hrs/week (24/7) |
| Monthly Cost | $4,000-$8,000+ | $500-$2,000 |
| Annual Hours | ~2,000 | ~8,760 |
| Cost per Task | ~$5.00 | ~$0.50 |
| **Cost Savings** | — | **85-90%** |
