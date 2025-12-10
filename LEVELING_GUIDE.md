# 📈 Leveling System Guide

> Engage your community with an XP-based progression system!

---

## ✨ Features

- 🎯 **Automatic XP** - Earn XP by chatting (15-25 XP per message)
- ⏱️ **Smart Cooldown** - 60-second cooldown prevents spam abuse
- 🎉 **Level Up Alerts** - Beautiful embed notifications
- 🏆 **Level Roles** - Auto-assign roles at specific levels
- 📊 **Leaderboards** - Compete with other members
- ⚡ **XP Multipliers** - Boost XP during events

---

## 📋 Commands Overview

### User Commands

| Command | Description |
|---------|-------------|
| `/rank` | View your rank, level, and XP progress |
| `/rank @user` | View another member's stats |
| `/leaderboard` | Server-wide ranking (10 per page) |

### Admin Commands

| Command | Description |
|---------|-------------|
| `/setxp @user 1000` | Set a user's total XP |
| `/addxp @user 500` | Add XP to a user |
| `/levelrole 10 @Role` | Assign role reward at level 10 |
| `/levelconfig` | Configure the leveling system |
| `/resetlevels` | ⚠️ Reset ALL leveling data |

---

## ⚙️ Configuration

### Enable/Disable Leveling

```bash
/levelconfig enabled:True
/levelconfig enabled:False
```

### Set XP Multiplier

```bash
/levelconfig multiplier:2.0   # Double XP event!
/levelconfig multiplier:1.0   # Normal XP
/levelconfig multiplier:0.5   # Half XP
```

### Custom Level-Up Channel

```bash
/levelconfig level_up_channel:#levels
```

---

## 🏆 Level Roles Setup

Award roles when members reach certain levels:

```bash
/levelrole level:5 role:@Newcomer
/levelrole level:10 role:@Regular
/levelrole level:20 role:@Active
/levelrole level:30 role:@Veteran
/levelrole level:50 role:@Legend
```

Roles are **automatically assigned** when a member levels up!

---

## 📐 XP Formula

The XP required for each level follows this formula:

```
XP_needed = 5 × (level²) + 50 × level + 100
```

### Level Thresholds

| Level | XP to Next Level | Total XP Needed |
|-------|-----------------|-----------------|
| 1 → 2 | 155 | 155 |
| 5 → 6 | 475 | 1,425 |
| 10 → 11 | 700 | 4,150 |
| 20 → 21 | 1,200 | 13,300 |
| 50 → 51 | 2,700 | 72,050 |

---

## 🔄 How It Works

```
┌─────────────────────────────────────────────────────┐
│  User sends message                                 │
│         ↓                                           │
│  Check cooldown (60 seconds since last XP)          │
│         ↓                                           │
│  Award 15-25 XP × multiplier                        │
│         ↓                                           │
│  Check if level up                                  │
│         ↓                                           │
│  ✅ Send notification + Award roles (if configured) │
└─────────────────────────────────────────────────────┘
```

---

## 💡 Pro Tips

### 🎊 Host Double XP Events

```bash
# Start event
/levelconfig multiplier:2.0

# End event (back to normal)
/levelconfig multiplier:1.0
```

### 🔔 Create a Dedicated Level Channel

Keep level-up notifications organized:

```bash
# Create #level-ups channel, then:
/levelconfig level_up_channel:#level-ups
```

### 🏅 Design a Role Hierarchy

```bash
/levelrole level:1 role:@Member
/levelrole level:5 role:@Chatter
/levelrole level:15 role:@Regular
/levelrole level:30 role:@Dedicated
/levelrole level:50 role:@Server Legend
```

---

## 🔧 Advanced Customization

### Modify XP Range (Code)

Edit `cogs/leveling.py` around line 92:

```python
# Default: 15-25 XP
xp_gain = random.randint(15, 25)

# Custom: 5-15 XP for slower progression
xp_gain = random.randint(5, 15)
```

### Modify Cooldown (Code)

Edit `cogs/leveling.py` around line 87:

```python
# Default: 60 seconds
if now - user_data['last_message'] < 60:

# Custom: 30 seconds for faster XP
if now - user_data['last_message'] < 30:
```

---

## 📁 Data Storage

| File | Purpose |
|------|---------|
| `leveling_data.json` | User XP, levels, message counts |
| `leveling_config.json` | Server settings, multipliers, role rewards |

---

## ❓ Troubleshooting

| Issue | Solution |
|-------|----------|
| Not gaining XP | Check `/levelconfig enabled:True`, wait 60s cooldown |
| Level roles not given | Verify bot has **Manage Roles** permission |
| Wrong XP multiplier | Run `/levelconfig multiplier:1.0` to reset |
| Leaderboard empty | Members need to send messages first |

---

<p align="center">
  <strong>Level up your server engagement! 🚀</strong>
</p>
