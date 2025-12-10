# 🎵 Music Player Guide

> Stream YouTube music directly in your Discord server!

---

## ✨ Features

- ▶️ **YouTube Playback** - Play any YouTube video/music
- 🔍 **Search Support** - Search by song name or URL
- 📋 **Unlimited Queue** - Add as many songs as you want
- 🔂 **Loop Modes** - Loop single track or entire queue
- 🔀 **Shuffle** - Randomize your queue
- 🔊 **Volume Control** - Adjust from 0-100%
- 📊 **Now Playing** - Beautiful track info embeds

---

## ⚠️ Prerequisites

Before using music features, you **must** install FFmpeg:

- 📖 [Windows Setup Guide](MUSIC_SETUP_WINDOWS.md)
- **Linux:** `sudo apt install ffmpeg`
- **macOS:** `brew install ffmpeg`

---

## 📋 Commands Reference

### Playback Controls

| Command | Description |
|---------|-------------|
| `/play <query>` | Play a song by URL or search |
| `/pause` | Pause current playback |
| `/resume` | Resume paused playback |
| `/skip` | Skip to next track |
| `/stop` | Stop playback and clear queue |
| `/disconnect` | Leave voice channel |

### Queue Management

| Command | Description |
|---------|-------------|
| `/queue` | View the current queue |
| `/nowplaying` | Show current track info |
| `/shuffle` | Randomize queue order |
| `/clear` | Clear the queue |

### Playback Options

| Command | Description |
|---------|-------------|
| `/volume <0-100>` | Set playback volume |
| `/loop` | Toggle loop for current track |
| `/loopqueue` | Toggle loop for entire queue |

---

## 🎯 Usage Examples

### Play by URL

```bash
/play https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

### Play by Search

```bash
/play Despacito
/play Shape of You Ed Sheeran
/play Believer Imagine Dragons
```

### Build a Playlist

```bash
/play Song 1        # Now Playing: Song 1
/play Song 2        # Added to queue: #1
/play Song 3        # Added to queue: #2
```

### Loop Your Favorite Song

```bash
/play Never Gonna Give You Up
/loop               # 🔂 Now looping current track!
```

---

## 🔄 Playback Flow

```
┌─────────────────────────────────────────┐
│  User: /play [song name]                │
│              ↓                          │
│  Bot searches YouTube                   │
│              ↓                          │
│  Bot joins user's voice channel         │
│              ↓                          │
│  If nothing playing → Play immediately  │
│  If already playing → Add to queue      │
│              ↓                          │
│  When song ends → Play next in queue    │
│              ↓                          │
│  Queue empty → Bot stays in channel     │
└─────────────────────────────────────────┘
```

---

## 🔂 Loop Modes

| Mode | Behavior |
|------|----------|
| **Normal** | Play queue, stop when empty |
| **Loop Track** (`/loop`) | Repeat current song forever |
| **Loop Queue** (`/loopqueue`) | Restart queue from beginning |

---

## 🎚️ Volume Control

```bash
/volume 100    # Maximum volume
/volume 50     # Half volume (recommended)
/volume 25     # Quiet mode
/volume 0      # Muted
```

**Tip:** Default volume is 50%. Adjust for your needs!

---

## 📊 Now Playing Display

When playing music, the bot shows:

```
🎵 Now Playing
━━━━━━━━━━━━━━━━━━━━━━━
Title: Song Name
Duration: 3:45
Channel: Artist Name
[Thumbnail Image]
```

---

## ⚠️ Limitations

| Limitation | Details |
|------------|---------|
| **YouTube Only** | No Spotify, SoundCloud, etc. |
| **No Playlists** | Only plays first video from playlist |
| **One Queue** | One queue per server |
| **Internet Dependent** | Streaming quality depends on connection |
| **FFmpeg Required** | Must be installed on host |

---

## ❓ Troubleshooting

| Issue | Solution |
|-------|----------|
| "Join a voice channel first!" | Join voice channel before `/play` |
| "Music player not available" | Install FFmpeg, see [setup guide](MUSIC_SETUP_WINDOWS.md) |
| Bot joins but no sound | Check Discord volume, `/volume`, bot permissions |
| "Error extracting video" | Video may be region-locked or private |
| Bot disconnects randomly | Normal if voice channel is empty |

---

## 💡 Pro Tips

### Create a DJ Role

Limit music commands to specific users (requires code modification).

### Quick Queue Check

```bash
/queue          # See upcoming tracks
/nowplaying     # See current track details
```

### Party Mode

```bash
/play Song 1
/play Song 2
/play Song 3
/shuffle        # Randomize!
/loopqueue      # Keep the party going!
```

---

## 🛠️ Dependencies

These are included in `requirements.txt`:

| Package | Purpose |
|---------|---------|
| `yt-dlp` | YouTube extraction |
| `PyNaCl` | Voice connection |
| `discord.py` | Bot framework |
| `ffmpeg` | Audio processing (system install) |

**Reinstall if issues occur:**
```bash
pip install --upgrade yt-dlp PyNaCl discord.py
```

---

## 🔮 Future Enhancements

- Spotify integration
- Per-user volume preferences
- Lyrics display (Genius API)
- Vote skip/DJ queue system
- Sound effects / DJ commands

---

<p align="center">
  <strong>Enjoy the music! 🎧</strong>
</p>
