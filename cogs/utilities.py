import discord
from discord.ext import commands
from discord import app_commands
import datetime
import platform
from typing import Optional
from i18n import i18n

try:
    import psutil  # type: ignore
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False

class Utilities(commands.Cog):
    """🔧 Tiện ích và thông tin server"""
    
    def __init__(self, bot):
        self.bot = bot
        self.start_time = datetime.datetime.now()
        
    # Server info
    @app_commands.command(name="serverinfo", description="Thông tin về server")
    async def serverinfo(self, interaction: discord.Interaction):
        guild = interaction.guild
        
        embed = discord.Embed(
            title=f"📊 Thông Tin Server: {guild.name}",
            color=discord.Color.blue(),
            timestamp=datetime.datetime.now()
        )
        
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        
        # Server stats
        total_members = guild.member_count
        bots = len([m for m in guild.members if m.bot])
        humans = total_members - bots
        
        text_channels = len(guild.text_channels)
        voice_channels = len(guild.voice_channels)
        categories = len(guild.categories)
        
        embed.add_field(name="👑 Chủ sở hữu", value=guild.owner.mention, inline=True)
        embed.add_field(name="🆔 ID", value=guild.id, inline=True)
        embed.add_field(name="📅 Ngày tạo", value=f"<t:{int(guild.created_at.timestamp())}:R>", inline=True)
        
        embed.add_field(name="👥 Thành viên", value=f"**Tổng:** {total_members}\n**Người:** {humans}\n**Bot:** {bots}", inline=True)
        embed.add_field(name="📢 Kênh", value=f"**Text:** {text_channels}\n**Voice:** {voice_channels}\n**Categories:** {categories}", inline=True)
        embed.add_field(name="🎭 Vai trò", value=len(guild.roles), inline=True)
        
        embed.add_field(name="😊 Emoji", value=len(guild.emojis), inline=True)
        embed.add_field(name="🚀 Boost", value=f"Level {guild.premium_tier}\n{guild.premium_subscription_count} boosts", inline=True)
        embed.add_field(name="🔒 Verification", value=str(guild.verification_level).capitalize(), inline=True)
        
        await interaction.response.send_message(embed=embed)
        
    # User info
    @app_commands.command(name="userinfo", description="Thông tin về người dùng")
    @app_commands.describe(member="Thành viên cần xem (để trống = bạn)")
    async def userinfo(self, interaction: discord.Interaction, member: Optional[discord.Member] = None):
        member = member or interaction.user
        
        embed = discord.Embed(
            title=f"👤 Thông Tin: {member.name}",
            color=member.color,
            timestamp=datetime.datetime.now()
        )
        
        embed.set_thumbnail(url=member.display_avatar.url)
        
        embed.add_field(name="🆔 ID", value=member.id, inline=True)
        embed.add_field(name="📛 Nickname", value=member.nick or "Không có", inline=True)
        embed.add_field(name="🤖 Bot", value="✅" if member.bot else "❌", inline=True)
        
        embed.add_field(name="📅 Tạo tài khoản", value=f"<t:{int(member.created_at.timestamp())}:R>", inline=True)
        embed.add_field(name="📥 Tham gia server", value=f"<t:{int(member.joined_at.timestamp())}:R>", inline=True)
        embed.add_field(name="🏆 Vai trò cao nhất", value=member.top_role.mention, inline=True)
        
        roles = [role.mention for role in member.roles[1:]]
        if roles:
            embed.add_field(name=f"🎭 Vai trò ({len(roles)})", value=" ".join(roles[:10]), inline=False)
            if len(roles) > 10:
                embed.set_footer(text=f"Và {len(roles) - 10} vai trò khác...")
        
        await interaction.response.send_message(embed=embed)
        
    # Bot info
    @app_commands.command(name="botinfo", description="Thông tin về bot")
    async def botinfo(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="🤖 Thông Tin Bot",
            color=discord.Color.blue(),
            timestamp=datetime.datetime.now()
        )
        
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        
        # Uptime
        uptime = datetime.datetime.now() - self.start_time
        hours, remainder = divmod(int(uptime.total_seconds()), 3600)
        minutes, seconds = divmod(remainder, 60)
        days, hours = divmod(hours, 24)
        
        # System info
        if HAS_PSUTIL:
            cpu_usage = psutil.cpu_percent()
            ram = psutil.virtual_memory()
            ram_usage = ram.percent
        else:
            cpu_usage = 0
            ram_usage = 0
        
        embed.add_field(name="👤 Tên", value=self.bot.user.name, inline=True)
        embed.add_field(name="🆔 ID", value=self.bot.user.id, inline=True)
        embed.add_field(name="⏰ Uptime", value=f"{days}d {hours}h {minutes}m {seconds}s", inline=True)
        
        embed.add_field(name="📊 Servers", value=len(self.bot.guilds), inline=True)
        embed.add_field(name="👥 Users", value=sum(g.member_count for g in self.bot.guilds), inline=True)
        embed.add_field(name="💬 Commands", value=len(self.bot.tree.get_commands()), inline=True)
        
        if HAS_PSUTIL:
            embed.add_field(name="💻 CPU", value=f"{cpu_usage}%", inline=True)
            embed.add_field(name="🎮 RAM", value=f"{ram_usage}%", inline=True)
        else:
            embed.add_field(name="💻 System", value="N/A", inline=True)
        embed.add_field(name="🐍 Python", value=platform.python_version(), inline=True)
        
        embed.add_field(name="📚 Discord.py", value=discord.__version__, inline=True)
        embed.add_field(name="🔧 Platform", value=platform.system(), inline=True)
        embed.add_field(name="⏱️ Latency", value=f"{round(self.bot.latency * 1000)}ms", inline=True)
        
        await interaction.response.send_message(embed=embed)
        
    # Avatar
    @app_commands.command(name="avatar", description="Xem avatar của người dùng")
    @app_commands.describe(member="Thành viên cần xem avatar (để trống = bạn)")
    async def avatar(self, interaction: discord.Interaction, member: Optional[discord.Member] = None):
        member = member or interaction.user
        
        embed = discord.Embed(
            title=f"🖼️ Avatar của {member.name}",
            color=member.color
        )
        embed.set_image(url=member.display_avatar.url)
        
        await interaction.response.send_message(embed=embed)
        
    # Banner
    @app_commands.command(name="banner", description="Xem banner của server")
    async def banner(self, interaction: discord.Interaction):
        guild = interaction.guild
        
        if not guild.banner:
            return await interaction.response.send_message(i18n.get('errors.no_banner', interaction.guild.id), ephemeral=True)
        
        embed = discord.Embed(
            title=f"🎨 Banner của {guild.name}",
            color=discord.Color.blue()
        )
        embed.set_image(url=guild.banner.url)
        
        await interaction.response.send_message(embed=embed)
        
    # Ping
    @app_commands.command(name="ping", description="Kiểm tra độ trễ của bot")
    async def ping(self, interaction: discord.Interaction):
        latency = round(self.bot.latency * 1000)
        
        embed = discord.Embed(
            title="🏓 Pong!",
            description=f"Độ trễ: **{latency}ms**",
            color=discord.Color.green() if latency < 100 else discord.Color.orange() if latency < 200 else discord.Color.red()
        )
        
        await interaction.response.send_message(embed=embed)
        
    # Emoji list
    @app_commands.command(name="emojis", description="Danh sách emoji trong server")
    async def emojis(self, interaction: discord.Interaction):
        emojis = interaction.guild.emojis
        
        if not emojis:
            return await interaction.response.send_message(i18n.get('errors.no_emoji', interaction.guild.id), ephemeral=True)
        
        emoji_list = " ".join([str(e) for e in emojis[:50]])
        
        embed = discord.Embed(
            title=f"😊 Emoji Server ({len(emojis)})",
            description=emoji_list,
            color=discord.Color.blue()
        )
        
        if len(emojis) > 50:
            embed.set_footer(text=f"Và {len(emojis) - 50} emoji khác...")
        
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Utilities(bot))
