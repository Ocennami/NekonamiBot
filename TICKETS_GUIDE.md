# 🎫 Ticket System Guide

> Professional support ticket system for your Discord server!

---

## ✨ Features

- 🔐 **Private Channels** - Each ticket is a private channel
- 🎯 **One-Click Creation** - Users click a button to open tickets
- 👥 **Support Roles** - Designated staff can view all tickets
- 📝 **Transcripts** - Conversation logs saved when closing
- 🔢 **Auto-Numbering** - Tickets numbered sequentially
- ➕ **Member Management** - Add/remove people from tickets

---

## 🚀 Initial Setup

### Step 1: Create a Category

Create a Discord category to hold ticket channels:
- Right-click server → **Create Category**
- Name it: `🎫 TICKETS` (or any name)

### Step 2: Configure the System

```bash
/ticketsetup category:🎫 TICKETS support_role:@Support log_channel:#ticket-logs
```

| Parameter | Required | Description |
|-----------|----------|-------------|
| `category` | ✅ Yes | Category for ticket channels |
| `support_role` | ❌ Optional | Role that can view all tickets |
| `log_channel` | ❌ Optional | Channel for ticket logs |

### Step 3: Create a Ticket Panel

```bash
/ticketpanel channel:#support
```

This creates an interactive panel with a **"Create Ticket"** button!

---

## 📋 Commands

| Command | Description |
|---------|-------------|
| `/ticketsetup` | Configure ticket system (Admin) |
| `/ticketpanel` | Create ticket creation panel (Admin) |
| `/close [reason]` | Close the current ticket |
| `/add @user` | Add someone to the ticket |
| `/remove @user` | Remove someone from the ticket |

---

## 🔄 How Tickets Work

### Creating a Ticket

```
┌──────────────────────────────────────┐
│  User clicks "🎫 Create Ticket"      │
│              ↓                       │
│  Bot checks: Open ticket exists?     │
│              ↓                       │
│  Creates private channel: ticket-1   │
│              ↓                       │
│  Sets permissions (user + support)   │
│              ↓                       │
│  Sends welcome message + close btn   │
│              ↓                       │
│  Logs "Ticket Created" (if enabled)  │
└──────────────────────────────────────┘
```

### Ticket Channel Permissions

| Who | Can View | Can Send | Can Manage |
|-----|----------|----------|------------|
| @everyone | ❌ | ❌ | ❌ |
| Ticket Creator | ✅ | ✅ | ❌ |
| @Support Role | ✅ | ✅ | ❌ |
| Bot | ✅ | ✅ | ✅ |

### Closing a Ticket

```
┌──────────────────────────────────────┐
│  /close or click "🔒 Close Ticket"   │
│              ↓                       │
│  Create transcript (save messages)   │
│              ↓                       │
│  Update ticket status to "closed"    │
│              ↓                       │
│  Send log with transcript summary    │
│              ↓                       │
│  Delete channel after 5 seconds      │
└──────────────────────────────────────┘
```

---

## 💬 Example Workflow

### User Creates a Ticket

1. User goes to `#support` channel
2. Clicks the **"🎫 Create Ticket"** button
3. A new channel `#ticket-1` appears
4. User explains their issue

### Support Responds

1. Staff with `@Support` role can see all tickets
2. Staff responds and helps the user
3. Can add others with `/add @Manager`

### Closing the Ticket

```bash
/close issue resolved
```

Or click the **"🔒 Close Ticket"** button.

---

## 📝 Log Examples

### Ticket Created Log

```
📢 Ticket Created
━━━━━━━━━━━━━━━━━━
User: @Username
Ticket: #ticket-5
```

### Ticket Closed Log

```
🔒 Ticket Closed
━━━━━━━━━━━━━━━━━━
Ticket: #5
Closed by: @Support
Reason: Issue resolved
Messages: 24
```

---

## ⚙️ Configuration Options

### Multiple Support Roles

Currently supports one support role. For multiple roles, modify the code in `cogs/tickets.py`.

### Ticket Categories (Advanced)

Create different ticket types:
1. Create multiple ticket panels
2. Or add a dropdown menu (requires code modification)

---

## 📁 Data Storage

| File | Purpose |
|------|---------|
| `ticket_config.json` | Category, support role, log channel |
| `tickets_data.json` | Active tickets, status, timestamps |

---

## ⚠️ Limitations

- Each user can only have **1 open ticket** at a time
- Must close existing ticket before opening a new one
- Transcript is logged but not exported as a file

---

## ❓ Troubleshooting

| Issue | Solution |
|-------|----------|
| "Ticket system not setup" | Run `/ticketsetup` first |
| "Category not found" | Category was deleted, run `/ticketsetup` again |
| "Cannot create channel" | Bot needs **Manage Channels** permission |
| User can't see ticket | Check category permissions |
| Button not working | Bot may have restarted, create new panel |

---

## 💡 Pro Tips

### Organize Your Tickets

```
📁 Server
├── 📁 🎫 TICKETS (category)
│   ├── #ticket-1
│   ├── #ticket-2
│   └── #ticket-3
├── #support (panel channel)
└── #ticket-logs
```

### Best Practices

1. **Clear Panel Message** - Let users know what tickets are for
2. **Train Your Staff** - Ensure they know the commands
3. **Review Logs** - Check `#ticket-logs` regularly
4. **Quick Response** - Enable notifications for the ticket category

---

<p align="center">
  <strong>Provide excellent support with tickets! 🎫</strong>
</p>
