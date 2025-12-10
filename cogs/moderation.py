import discord
from discord.ext import commands
from discord import app_commands
from datetime import timedelta
import asyncio
from i18n import i18n

class Moderation(commands.Cog):
    """🛡️ Lệnh quản lý và kiểm duyệt server"""
    
    def __init__(self, bot):
        self.bot = bot
        
    # Kick member
    @app_commands.command(name="kick", description="Kick một thành viên khỏi server")
    @app_commands.describe(member="Thành viên cần kick", reason="Lý do kick")
    @app_commands.checks.has_permissions(kick_members=True)
    async def kick(self, interaction: discord.Interaction, member: discord.Member, reason: str = None):
        guild_id = interaction.guild.id
        reason = reason or i18n.get('common.no_reason', guild_id)
        
        if member.top_role >= interaction.user.top_role:
            return await interaction.response.send_message(
                i18n.get('errors.higher_role', guild_id, action='kick'), 
                ephemeral=True
            )
        
        await member.kick(reason=reason)
        
        embed = discord.Embed(
            title=i18n.get('moderation.kick_title', guild_id),
            color=discord.Color.orange(),
            description=f"**{i18n.get('common.member', guild_id)}:** {member.mention}\n**{i18n.get('common.executor', guild_id)}:** {interaction.user.mention}\n**{i18n.get('common.reason', guild_id)}:** {reason}"
        )
        await interaction.response.send_message(embed=embed)
        
    # Ban member
    @app_commands.command(name="ban", description="Ban một thành viên khỏi server")
    @app_commands.describe(member="Thành viên cần ban", reason="Lý do ban", delete_messages="Xóa tin nhắn trong bao nhiêu ngày (0-7)")
    @app_commands.checks.has_permissions(ban_members=True)
    async def ban(self, interaction: discord.Interaction, member: discord.Member, reason: str = None, delete_messages: int = 0):
        guild_id = interaction.guild.id
        reason = reason or i18n.get('common.no_reason', guild_id)
        
        if member.top_role >= interaction.user.top_role:
            return await interaction.response.send_message(
                i18n.get('errors.higher_role', guild_id, action='ban'), 
                ephemeral=True
            )
        
        await member.ban(reason=reason, delete_message_days=min(delete_messages, 7))
        
        embed = discord.Embed(
            title=i18n.get('moderation.ban_title', guild_id),
            color=discord.Color.red(),
            description=f"**{i18n.get('common.member', guild_id)}:** {member.mention}\n**{i18n.get('common.executor', guild_id)}:** {interaction.user.mention}\n**{i18n.get('common.reason', guild_id)}:** {reason}"
        )
        await interaction.response.send_message(embed=embed)
        
    # Unban member
    @app_commands.command(name="unban", description="Unban một thành viên")
    @app_commands.describe(user_id="ID của người dùng cần unban")
    @app_commands.checks.has_permissions(ban_members=True)
    async def unban(self, interaction: discord.Interaction, user_id: str):
        guild_id = interaction.guild.id
        try:
            user = await self.bot.fetch_user(int(user_id))
            await interaction.guild.unban(user)
            
            embed = discord.Embed(
                title=i18n.get('moderation.unban_title', guild_id),
                color=discord.Color.green(),
                description=f"**{i18n.get('logging.user_label', guild_id)}:** {user.mention}\n**{i18n.get('common.executor', guild_id)}:** {interaction.user.mention}"
            )
            await interaction.response.send_message(embed=embed)
        except:
            await interaction.response.send_message(
                i18n.get('errors.user_not_banned', guild_id), 
                ephemeral=True
            )
            
    # Timeout member
    @app_commands.command(name="timeout", description="Timeout một thành viên")
    @app_commands.describe(member="Thành viên cần timeout", duration="Thời gian (phút)", reason="Lý do")
    @app_commands.checks.has_permissions(moderate_members=True)
    async def timeout(self, interaction: discord.Interaction, member: discord.Member, duration: int, reason: str = None):
        guild_id = interaction.guild.id
        reason = reason or i18n.get('common.no_reason', guild_id)
        
        if member.top_role >= interaction.user.top_role:
            return await interaction.response.send_message(
                i18n.get('errors.higher_role', guild_id, action='timeout'), 
                ephemeral=True
            )
        
        await member.timeout(timedelta(minutes=duration), reason=reason)
        
        embed = discord.Embed(
            title=i18n.get('moderation.timeout_title', guild_id),
            color=discord.Color.orange(),
            description=f"**{i18n.get('common.member', guild_id)}:** {member.mention}\n**{i18n.get('common.duration', guild_id)}:** {i18n.get('moderation.time_minutes', guild_id, duration=duration)}\n**{i18n.get('common.executor', guild_id)}:** {interaction.user.mention}\n**{i18n.get('common.reason', guild_id)}:** {reason}"
        )
        await interaction.response.send_message(embed=embed)
        
    # Remove timeout
    @app_commands.command(name="untimeout", description="Gỡ timeout cho thành viên")
    @app_commands.describe(member="Thành viên cần gỡ timeout")
    @app_commands.checks.has_permissions(moderate_members=True)
    async def untimeout(self, interaction: discord.Interaction, member: discord.Member):
        guild_id = interaction.guild.id
        await member.timeout(None)
        
        embed = discord.Embed(
            title=i18n.get('moderation.untimeout_title', guild_id),
            color=discord.Color.green(),
            description=f"**{i18n.get('common.member', guild_id)}:** {member.mention}\n**{i18n.get('common.executor', guild_id)}:** {interaction.user.mention}"
        )
        await interaction.response.send_message(embed=embed)
        
    # Clear messages
    @app_commands.command(name="clear", description="Xóa tin nhắn trong kênh")
    @app_commands.describe(amount="Số lượng tin nhắn cần xóa (1-100)")
    @app_commands.checks.has_permissions(manage_messages=True)
    async def clear(self, interaction: discord.Interaction, amount: int):
        guild_id = interaction.guild.id
        if amount < 1 or amount > 100:
            return await interaction.response.send_message(
                i18n.get('errors.amount_range', guild_id, min=1, max=100), 
                ephemeral=True
            )
        
        await interaction.response.defer(ephemeral=True)
        deleted = await interaction.channel.purge(limit=amount)
        
        await interaction.followup.send(
            i18n.get('moderation.clear_success', guild_id, count=len(deleted)), 
            ephemeral=True
        )
        
    # Warn member
    @app_commands.command(name="warn", description="Cảnh cáo một thành viên")
    @app_commands.describe(member="Thành viên cần cảnh cáo", reason="Lý do cảnh cáo")
    @app_commands.checks.has_permissions(manage_messages=True)
    async def warn(self, interaction: discord.Interaction, member: discord.Member, reason: str):
        guild_id = interaction.guild.id
        embed = discord.Embed(
            title=i18n.get('moderation.warn_title', guild_id),
            color=discord.Color.yellow(),
            description=f"**{i18n.get('common.member', guild_id)}:** {member.mention}\n**{i18n.get('common.executor', guild_id)}:** {interaction.user.mention}\n**{i18n.get('common.reason', guild_id)}:** {reason}"
        )
        
        await interaction.response.send_message(embed=embed)
        
        try:
            dm_embed = discord.Embed(
                title=i18n.get('moderation.warn_dm_title', guild_id, server=interaction.guild.name),
                color=discord.Color.yellow(),
                description=f"**{i18n.get('common.reason', guild_id)}:** {reason}\n**{i18n.get('moderation.warned_by', guild_id)}:** {interaction.user.name}"
            )
            await member.send(embed=dm_embed)
        except:
            pass
            
    # Slowmode
    @app_commands.command(name="slowmode", description="Đặt slowmode cho kênh")
    @app_commands.describe(seconds="Thời gian chờ giữa các tin nhắn (giây, 0 = tắt)")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def slowmode(self, interaction: discord.Interaction, seconds: int):
        guild_id = interaction.guild.id
        await interaction.channel.edit(slowmode_delay=seconds)
        
        if seconds == 0:
            await interaction.response.send_message(i18n.get('moderation.slowmode_off', guild_id))
        else:
            await interaction.response.send_message(
                i18n.get('moderation.slowmode_on', guild_id, seconds=seconds)
            )
            
    # Lock channel
    @app_commands.command(name="lock", description="Khóa kênh (không cho gửi tin nhắn)")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def lock(self, interaction: discord.Interaction):
        guild_id = interaction.guild.id
        await interaction.channel.set_permissions(interaction.guild.default_role, send_messages=False)
        await interaction.response.send_message(i18n.get('moderation.lock_success', guild_id))
        
    # Unlock channel
    @app_commands.command(name="unlock", description="Mở khóa kênh")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def unlock(self, interaction: discord.Interaction):
        guild_id = interaction.guild.id
        await interaction.channel.set_permissions(interaction.guild.default_role, send_messages=True)
        await interaction.response.send_message(i18n.get('moderation.unlock_success', guild_id))
        
    # Nuke channel (delete and recreate)
    @app_commands.command(name="nuke", description="Xóa và tạo lại kênh (xóa toàn bộ tin nhắn)")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def nuke(self, interaction: discord.Interaction):
        guild_id = interaction.guild.id
        channel = interaction.channel
        position = channel.position
        
        await interaction.response.send_message(i18n.get('moderation.nuke_warning', guild_id))
        
        new_channel = await channel.clone()
        await new_channel.edit(position=position)
        await channel.delete()
        
        embed = discord.Embed(
            title=i18n.get('moderation.nuke_title', guild_id),
            description=i18n.get('moderation.nuke_description', guild_id, user=interaction.user.mention),
            color=discord.Color.red()
        )
        await new_channel.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Moderation(bot))

