<p align="center">
  <img src="https://i.imgur.com/7X4PJSQ.png" width="200" alt="NekonamiBot Logo">
</p>

<h1 align="center">🐱 NekonamiBot</h1>
<p align="center">
  <strong>The Ultimate All-in-One Discord Bot</strong><br>
  <em>Moderation • Leveling • Music • Tickets • Welcome • And More!</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/discord.py-2.3+-blue?logo=discord" alt="discord.py">
  <img src="https://img.shields.io/badge/python-3.8+-yellow?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/commands-60+-green" alt="Commands">
  <img src="https://img.shields.io/badge/license-MIT-purple" alt="License">
</p>

---

## ✨ Features at a Glance

| Category | Features |
|----------|----------|
| 🛡️ **Moderation** | Kick, Ban, Timeout, Warn, Clear, Lock/Unlock, Nuke |
| 🎭 **Roles** | Add/Remove, Create/Delete, Mass-Role, Role Info |
| 📈 **Leveling** | XP System, Leaderboards, Level Roles, Custom Multipliers |
| 🎫 **Tickets** | Support Tickets, Auto-Logging, Transcripts |
| 🎵 **Music** | YouTube Playback, Queue, Loop, Volume Control |
| 🎉 **Welcome** | Custom Messages, Auto-Role, Goodbye Messages |
| 📝 **Logging** | Message Edits/Deletes, Member Join/Leave, Role Changes |
| 🎮 **Fun** | 8ball, Coinflip, Dice, Meme, RPS, and more! |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Discord Bot Token
- FFmpeg (for music features)

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd NekonamiBot

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your DISCORD_TOKEN

# Run the bot
python main.py
```

### Getting Your Bot Token

1. Visit [Discord Developer Portal](https://discord.com/developers/applications)
2. Click **New Application** → Name your bot → Create
3. Navigate to **Bot** tab → **Reset Token** → Copy
4. Enable **Privileged Gateway Intents**:
   - ✅ Presence Intent
   - ✅ Server Members Intent  
   - ✅ Message Content Intent

---

## 📋 Command Reference

> All commands use **Slash Commands** (`/command`)

### 🛡️ Moderation

| Command | Description |
|---------|-------------|
| `/kick` | Kick a member from the server |
| `/ban` | Ban a member from the server |
| `/unban` | Unban a user by ID |
| `/timeout` | Timeout a member (mute) |
| `/untimeout` | Remove timeout from a member |
| `/clear` | Bulk delete messages (1-100) |
| `/warn` | Issue a warning to a member |
| `/slowmode` | Set channel slowmode |
| `/lock` / `/unlock` | Lock/unlock a channel |
| `/nuke` | Delete and recreate a channel |

### 🎭 Role Management

| Command | Description |
|---------|-------------|
| `/addrole` | Add a role to a member |
| `/removerole` | Remove a role from a member |
| `/createrole` | Create a new role |
| `/deleterole` | Delete a role |
| `/roleinfo` | View role information |
| `/roles` | List all server roles |
| `/roleall` | Add a role to all members |

### 📈 Leveling System

| Command | Description |
|---------|-------------|
| `/rank` | View your rank and level |
| `/leaderboard` | Server leaderboard |
| `/setxp` | Set XP for a member (Admin) |
| `/addxp` | Add XP to a member (Admin) |
| `/levelrole` | Set level reward roles (Admin) |
| `/levelconfig` | Configure leveling system (Admin) |

### 🎫 Ticket System

| Command | Description |
|---------|-------------|
| `/ticketsetup` | Configure ticket system (Admin) |
| `/ticketpanel` | Create a ticket panel (Admin) |
| `/close` | Close the current ticket |
| `/add` | Add someone to ticket |
| `/remove` | Remove someone from ticket |

### 🎵 Music Player

| Command | Description |
|---------|-------------|
| `/play` | Play a song from YouTube |
| `/pause` / `/resume` | Pause/resume playback |
| `/skip` | Skip current track |
| `/stop` | Stop playback and clear queue |
| `/queue` | View the music queue |
| `/nowplaying` | Show current track |
| `/volume` | Adjust volume (0-100) |
| `/loop` / `/loopqueue` | Toggle loop modes |
| `/shuffle` | Shuffle the queue |

### 🔧 Utilities

| Command | Description |
|---------|-------------|
| `/serverinfo` | Detailed server information |
| `/userinfo` | User profile information |
| `/botinfo` | Bot stats and system info |
| `/avatar` | View user avatar |
| `/ping` | Check bot latency |
| `/emojis` | List server emojis |

### 🎮 Fun Commands

| Command | Description |
|---------|-------------|
| `/8ball` | Ask the magic 8ball |
| `/coinflip` | Flip a coin |
| `/dice` | Roll dice |
| `/random` | Generate random number |
| `/choose` | Random choice from list |
| `/meme` | Get a random meme |
| `/rps` | Rock Paper Scissors |
| `/say` | Make the bot repeat you |
| `/embed` | Create a custom embed |

---

## ⚙️ Configuration

### Welcome System Variables

Use these placeholders in your welcome/goodbye messages:

| Variable | Description |
|----------|-------------|
| `{mention}` | Mentions the member |
| `{user}` | Member's username |
| `{server}` | Server name |
| `{count}` | Total member count |

**Example:**
```
/setwelcome #welcome "Welcome {mention} to {server}! You are member #{count}!"
```

### Logging System

Create a channel named one of the following for automatic logging:
- `logs`
- `bot-logs`
- `server-logs`

---

## 📁 Project Structure

```
NekonamiBot/
├── 📄 main.py              # Bot entry point
├── 📄 requirements.txt     # Python dependencies
├── 📄 .env                 # Bot token (not committed)
├── 📁 cogs/                # Feature modules
│   ├── moderation.py       # Moderation commands
│   ├── roles.py            # Role management
│   ├── utilities.py        # Utility commands
│   ├── fun.py              # Fun commands
│   ├── welcome.py          # Welcome system
│   ├── logging.py          # Event logging
│   ├── leveling.py         # XP & leveling system
│   ├── tickets.py          # Ticket support system
│   ├── music.py            # Music player
│   └── help.py             # Help system
├── 📄 leveling_data.json   # User XP data
├── 📄 welcome_config.json  # Welcome settings
└── 📄 bot.log              # Log file
```

---

## 🔐 Required Permissions

The bot needs these permissions for full functionality:

- Manage Roles
- Manage Channels
- Kick Members
- Ban Members
- Moderate Members
- Manage Messages
- Send Messages
- Embed Links
- Attach Files
- Read Message History
- Add Reactions
- Connect & Speak (for music)

---

## 🛠️ Technology Stack

- **discord.py 2.3+** - Modern Discord API wrapper
- **yt-dlp** - YouTube streaming
- **FFmpeg** - Audio processing
- **Pillow** - Image manipulation
- **psutil** - System monitoring
- **aiohttp** - Async HTTP requests

---

## 📊 Statistics

- **60+** Slash Commands
- **10** Feature Modules (Cogs)
- **3** Advanced Systems (Leveling, Tickets, Music)
- Full auto-logging capability
- Modular & scalable architecture

---

## 📚 Documentation

- [Quick Start Guide](QUICK_START.md)
- [Leveling System Guide](LEVELING_GUIDE.md)
- [Ticket System Guide](TICKETS_GUIDE.md)
- [Music Player Guide](MUSIC_GUIDE.md)
- [Music Setup for Windows](MUSIC_SETUP_WINDOWS.md)

---

## 📝 License

This project is licensed under the **MIT License** - feel free to use and modify!

---

<p align="center">
  Made with ❤️ using discord.py<br>
  <strong>Remember to enable all Privileged Gateway Intents!</strong>
</p>
