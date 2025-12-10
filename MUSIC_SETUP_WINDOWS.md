# 🎵 Music Setup for Windows

> Complete guide to setting up FFmpeg for music playback on Windows.

---

## 🚀 Method 1: Manual Installation (Recommended)

### Step 1: Download FFmpeg

1. Go to: https://www.gyan.dev/ffmpeg/builds/
2. Download: **ffmpeg-release-essentials.zip**
3. Extract to: `C:\ffmpeg`

Your folder structure should look like:
```
C:\ffmpeg\
├── bin\
│   ├── ffmpeg.exe    ← This is what we need!
│   ├── ffplay.exe
│   └── ffprobe.exe
├── doc\
└── presets\
```

### Step 2: Add to System PATH

1. Press `Win + R`
2. Type `sysdm.cpl` → Press Enter
3. Click **Advanced** tab
4. Click **Environment Variables**
5. Under **System variables**, find **Path** → Click **Edit**
6. Click **New**
7. Add: `C:\ffmpeg\bin`
8. Click **OK** → **OK** → **OK**

### Step 3: Verify Installation

Open a **NEW** PowerShell window:

```powershell
ffmpeg -version
```

**Success!** You should see version info. ✅

---

## ⚡ Method 2: Using Chocolatey (Faster)

### Install Chocolatey

Open PowerShell **as Administrator**:

```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
```

### Install FFmpeg

```powershell
choco install ffmpeg -y
```

### Verify

```powershell
ffmpeg -version
```

---

## 📦 Method 3: Using Scoop

### Install Scoop

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
irm get.scoop.sh | iex
```

### Install FFmpeg

```powershell
scoop install ffmpeg
```

---

## ✅ Test the Music Player

1. **Restart your bot** (important!)
2. Join a voice channel in Discord
3. Run:
   ```
   /play never gonna give you up
   ```
4. 🎵 If music plays, you're done!

### Quick Command Reference

```bash
/play <song>        # Play music
/pause              # Pause
/resume             # Resume
/skip               # Next song
/queue              # View queue
/volume 50          # Set volume
/disconnect         # Leave voice
```

---

## ❓ Troubleshooting

### ❌ "ffmpeg is not recognized as a command"

**Causes:**
- FFmpeg not in PATH
- Terminal not restarted after adding PATH

**Solutions:**
1. Close ALL PowerShell/CMD windows
2. Open a NEW terminal
3. Try `ffmpeg -version` again
4. If still failing, double-check the PATH entry

### ❌ "System cannot find the path specified"

**Cause:** Wrong path or missing files

**Solutions:**
1. Verify `C:\ffmpeg\bin\ffmpeg.exe` exists
2. If not, re-download and extract properly
3. Ensure PATH is exactly: `C:\ffmpeg\bin` (no `\ffmpeg.exe`)

### ❌ Bot still can't play music

**Solutions:**
1. **Restart the bot** after installing FFmpeg
2. Check bot has **Connect** and **Speak** permissions
3. Test with a simple URL:
   ```
   /play https://www.youtube.com/watch?v=dQw4w9WgXcQ
   ```

### ❌ Music is choppy or laggy

**Solutions:**
1. Check internet connection
2. Lower volume: `/volume 30`
3. Server hosting the bot may need more resources

---

## 📋 Requirements Checklist

| Requirement | How to Verify |
|-------------|---------------|
| FFmpeg installed | `ffmpeg -version` |
| FFmpeg in PATH | Command works in new terminal |
| Bot permissions | Connect + Speak in voice |
| Dependencies | `pip install yt-dlp PyNaCl` |

---

## 🔧 Bot Dependencies

Ensure these are installed (already in `requirements.txt`):

```powershell
pip install --upgrade yt-dlp PyNaCl discord.py
```

---

## 📝 Quick Reference Card

```
┌─────────────────────────────────────────┐
│  🎵 MUSIC COMMANDS CHEAT SHEET          │
├─────────────────────────────────────────┤
│  PLAYBACK                               │
│  /play <song>      Play/search song     │
│  /pause            Pause playback       │
│  /resume           Resume playback      │
│  /skip             Skip to next         │
│  /stop             Stop + clear queue   │
│  /disconnect       Leave voice          │
├─────────────────────────────────────────┤
│  QUEUE                                  │
│  /queue            View queue           │
│  /shuffle          Randomize queue      │
│  /clear            Clear queue          │
├─────────────────────────────────────────┤
│  OPTIONS                                │
│  /volume 50        Set volume (0-100)   │
│  /loop             Loop current song    │
│  /loopqueue        Loop entire queue    │
│  /nowplaying       Show current song    │
└─────────────────────────────────────────┘
```

---

## ⚠️ Important Notes

> **FFmpeg must be in PATH** - Just copying files isn't enough!

> **Restart terminal** after modifying PATH - Changes only apply to new windows.

> **Bot needs voice permissions** - Connect and Speak are required.

> **YouTube only** - Spotify/SoundCloud require additional setup.

---

<p align="center">
  <strong>Happy listening! 🎧</strong>
</p>
