import discord
from discord.ext import commands
import datetime
from i18n import i18n

class Logging(commands.Cog):
    """📝 Hệ thống log các sự kiện trong server"""
    
    def __init__(self, bot):
        self.bot = bot
        self.log_channel_id = None  # Có thể set qua command
        
    def get_log_channel(self, guild):
        """Tìm kênh log (tìm kênh tên 'logs' hoặc 'bot-logs')"""
        for channel in guild.text_channels:
            if channel.name.lower() in ['logs', 'bot-logs', 'server-logs']:
                return channel
        return None
        
    @commands.Cog.listener()
    async def on_message_delete(self, message):
        """Log khi tin nhắn bị xóa"""
        if message.author.bot:
            return
        
        log_channel = self.get_log_channel(message.guild)
        if not log_channel:
            return
        
        embed = discord.Embed(
            title="🗑️ Tin Nhắn Bị Xóa",
            color=discord.Color.red(),
            timestamp=datetime.datetime.now()
        )
        
        embed.add_field(name="Người gửi", value=message.author.mention, inline=True)
        embed.add_field(name="Kênh", value=message.channel.mention, inline=True)
        embed.add_field(name="Nội dung", value=message.content[:1024] if message.content else "*Không có nội dung*", inline=False)
        
        if message.attachments:
            embed.add_field(name="File đính kèm", value=f"{len(message.attachments)} file", inline=False)
        
        await log_channel.send(embed=embed)
        
    @commands.Cog.listener()
    async def on_message_edit(self, before, after):
        """Log khi tin nhắn được chỉnh sửa"""
        if before.author.bot or before.content == after.content:
            return
        
        log_channel = self.get_log_channel(before.guild)
        if not log_channel:
            return
        
        embed = discord.Embed(
            title="✏️ Tin Nhắn Được Chỉnh Sửa",
            color=discord.Color.orange(),
            timestamp=datetime.datetime.now()
        )
        
        embed.add_field(name="Người gửi", value=before.author.mention, inline=True)
        embed.add_field(name="Kênh", value=before.channel.mention, inline=True)
        embed.add_field(name="Trước", value=before.content[:1024] if before.content else "*Không có nội dung*", inline=False)
        embed.add_field(name="Sau", value=after.content[:1024] if after.content else "*Không có nội dung*", inline=False)
        embed.add_field(name="Link", value=f"[Nhảy tới tin nhắn]({after.jump_url})", inline=False)
        
        await log_channel.send(embed=embed)
        
    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Log khi thành viên mới tham gia"""
        log_channel = self.get_log_channel(member.guild)
        if not log_channel:
            return
        
        embed = discord.Embed(
            title="👋 Thành Viên Mới Tham Gia",
            color=discord.Color.green(),
            timestamp=datetime.datetime.now()
        )
        
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.add_field(name="Thành viên", value=f"{member.mention} ({member.name})", inline=True)
        embed.add_field(name="ID", value=member.id, inline=True)
        embed.add_field(name="Tài khoản tạo", value=f"<t:{int(member.created_at.timestamp())}:R>", inline=False)
        embed.set_footer(text=f"Thành viên thứ {member.guild.member_count}")
        
        await log_channel.send(embed=embed)
        
    @commands.Cog.listener()
    async def on_member_remove(self, member):
        """Log khi thành viên rời server"""
        log_channel = self.get_log_channel(member.guild)
        if not log_channel:
            return
        
        embed = discord.Embed(
            title="👋 Thành Viên Rời Đi",
            color=discord.Color.red(),
            timestamp=datetime.datetime.now()
        )
        
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.add_field(name="Thành viên", value=f"{member.mention} ({member.name})", inline=True)
        embed.add_field(name="ID", value=member.id, inline=True)
        embed.add_field(name="Tham gia lúc", value=f"<t:{int(member.joined_at.timestamp())}:R>" if member.joined_at else "Không rõ", inline=False)
        embed.set_footer(text=f"Còn lại {member.guild.member_count} thành viên")
        
        await log_channel.send(embed=embed)
        
    @commands.Cog.listener()
    async def on_member_update(self, before, after):
        """Log khi thành viên cập nhật (role, nickname, etc.)"""
        log_channel = self.get_log_channel(before.guild)
        if not log_channel:
            return
        
        # Nickname change
        if before.nick != after.nick:
            embed = discord.Embed(
                title="📝 Nickname Thay Đổi",
                color=discord.Color.blue(),
                timestamp=datetime.datetime.now()
            )
            embed.add_field(name="Thành viên", value=after.mention, inline=True)
            embed.add_field(name="Trước", value=before.nick or "*Không có*", inline=True)
            embed.add_field(name="Sau", value=after.nick or "*Không có*", inline=True)
            await log_channel.send(embed=embed)
        
        # Role change
        if before.roles != after.roles:
            added = [role for role in after.roles if role not in before.roles]
            removed = [role for role in before.roles if role not in after.roles]
            
            if added or removed:
                embed = discord.Embed(
                    title="🎭 Vai Trò Thay Đổi",
                    color=discord.Color.purple(),
                    timestamp=datetime.datetime.now()
                )
                embed.add_field(name="Thành viên", value=after.mention, inline=False)
                
                if added:
                    embed.add_field(name="➕ Thêm", value=" ".join([r.mention for r in added]), inline=False)
                if removed:
                    embed.add_field(name="➖ Gỡ", value=" ".join([r.mention for r in removed]), inline=False)
                
                await log_channel.send(embed=embed)
                
    @commands.Cog.listener()
    async def on_member_ban(self, guild, user):
        """Log khi thành viên bị ban"""
        log_channel = self.get_log_channel(guild)
        if not log_channel:
            return
        
        embed = discord.Embed(
            title="🔨 Thành Viên Bị Ban",
            color=discord.Color.dark_red(),
            timestamp=datetime.datetime.now()
        )
        
        embed.set_thumbnail(url=user.display_avatar.url)
        embed.add_field(name="Người dùng", value=f"{user.mention} ({user.name})", inline=True)
        embed.add_field(name="ID", value=user.id, inline=True)
        
        await log_channel.send(embed=embed)
        
    @commands.Cog.listener()
    async def on_member_unban(self, guild, user):
        """Log khi thành viên được unban"""
        log_channel = self.get_log_channel(guild)
        if not log_channel:
            return
        
        embed = discord.Embed(
            title="✅ Thành Viên Được Unban",
            color=discord.Color.green(),
            timestamp=datetime.datetime.now()
        )
        
        embed.set_thumbnail(url=user.display_avatar.url)
        embed.add_field(name="Người dùng", value=f"{user.mention} ({user.name})", inline=True)
        embed.add_field(name="ID", value=user.id, inline=True)
        
        await log_channel.send(embed=embed)
        
    @commands.Cog.listener()
    async def on_guild_channel_create(self, channel):
        """Log khi kênh được tạo"""
        log_channel = self.get_log_channel(channel.guild)
        if not log_channel:
            return
        
        embed = discord.Embed(
            title="📢 Kênh Mới Được Tạo",
            color=discord.Color.green(),
            timestamp=datetime.datetime.now()
        )
        
        embed.add_field(name="Kênh", value=channel.mention, inline=True)
        embed.add_field(name="Loại", value=str(channel.type).replace("_", " ").title(), inline=True)
        embed.add_field(name="ID", value=channel.id, inline=True)
        
        await log_channel.send(embed=embed)
        
    @commands.Cog.listener()
    async def on_guild_channel_delete(self, channel):
        """Log khi kênh bị xóa"""
        log_channel = self.get_log_channel(channel.guild)
        if not log_channel or channel.id == log_channel.id:
            return
        
        embed = discord.Embed(
            title="🗑️ Kênh Bị Xóa",
            color=discord.Color.red(),
            timestamp=datetime.datetime.now()
        )
        
        embed.add_field(name="Tên kênh", value=channel.name, inline=True)
        embed.add_field(name="Loại", value=str(channel.type).replace("_", " ").title(), inline=True)
        embed.add_field(name="ID", value=channel.id, inline=True)
        
        await log_channel.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Logging(bot))
