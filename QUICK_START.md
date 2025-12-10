# 🚀 Quick Start Guide

> Get NekonamiBot running in **under 5 minutes!**

---

## ⚡ Speed Run Setup

### Step 1: Install Dependencies (30 seconds)

```bash
pip install -r requirements.txt
```

### Step 2: Configure Bot Token (2 minutes)

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` and add your token:
   ```env
   DISCORD_TOKEN=your_bot_token_here
   ```

### Step 3: Get Your Bot Token

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click **New Application** → Name it → Create
3. Navigate to **Bot** tab → **Reset Token** → Copy it
4. **Enable these Intents:**
   - ✅ Presence Intent
   - ✅ Server Members Intent
   - ✅ Message Content Intent
5. Click **Save Changes**

### Step 4: Launch the Bot (10 seconds)

```bash
python main.py
```

**Success!** You should see:
```
🤖 NekonamiBot (ID: xxx) is now online!
📊 Connected to X server(s)
```

### Step 5: Invite Bot to Your Server

1. Go to **OAuth2** → **URL Generator**
2. Select scopes:
   - ✅ `bot`
   - ✅ `applications.commands`
3. Select **Administrator** permission (or configure individually)
4. Copy the generated URL → Open in browser → Select server → Authorize

---

## 🎯 Feature Setup Checklist

### ✅ Logging System (Instant)

Just create a channel named one of:
- `logs`
- `bot-logs`
- `server-logs`

The bot auto-detects and starts logging! 

### ✅ Welcome System (1 minute)

```bash
/setwelcome channel:#welcome message:Welcome {mention} to {server}!
/setautorole role:@Member
```

### ✅ Leveling System (1 minute)

```bash
/levelconfig enabled:True multiplier:1.0
/levelrole level:10 role:@Active
/levelrole level:25 role:@Super Active
```

### ✅ Ticket System (2 minutes)

1. Create a category called `🎫 TICKETS`
2. Run:
   ```bash
   /ticketsetup category:🎫 TICKETS support_role:@Support log_channel:#ticket-logs
   /ticketpanel channel:#support
   ```

### ✅ Music Player (3 minutes)

**Windows:**
1. Download [FFmpeg](https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip)
2. Extract to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to your PATH:
   - Press `Win + R` → Type `sysdm.cpl` → OK
   - Go to **Advanced** → **Environment Variables**
   - Find **Path** in System variables → **Edit** → **New**
   - Add: `C:\ffmpeg\bin` → OK → OK → OK
4. Open a **new** terminal and test:
   ```bash
   ffmpeg -version
   ```
5. Restart the bot

**Test Music:**
```bash
# Join a voice channel first!
/play despacito
/queue
/skip
```

---

## ✅ Complete Setup Checklist

- [ ] Bot is online and in your server
- [ ] `#logs` channel created
- [ ] Welcome system configured (`/setwelcome`)
- [ ] Auto-role configured (`/setautorole`)
- [ ] Leveling enabled (`/levelconfig`)
- [ ] Level roles set up (`/levelrole`)
- [ ] Ticket system configured (`/ticketsetup`)
- [ ] Ticket panel created (`/ticketpanel`)
- [ ] FFmpeg installed (for music)
- [ ] Music tested (`/play`)

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| **Bot not online** | Check token in `.env`, verify Intents are enabled |
| **Commands not showing** | Wait a few minutes for sync, or kick/reinvite bot |
| **Music not playing** | Run `ffmpeg -version`, ensure it's in PATH, restart bot |
| **XP not accumulating** | Enable with `/levelconfig enabled:True`, wait 60s cooldown |
| **Tickets failing** | Verify bot has **Manage Channels** permission |

---

## 📚 Further Reading

- 📖 [README.md](README.md) - Full documentation
- 📈 [LEVELING_GUIDE.md](LEVELING_GUIDE.md) - Leveling deep dive
- 🎫 [TICKETS_GUIDE.md](TICKETS_GUIDE.md) - Ticket system guide
- 🎵 [MUSIC_GUIDE.md](MUSIC_GUIDE.md) - Music player guide

---

<p align="center">
  <strong>🎉 You're all set!</strong><br>
  Use <code>/help</code> to explore <strong>60+ commands</strong>!
</p>
